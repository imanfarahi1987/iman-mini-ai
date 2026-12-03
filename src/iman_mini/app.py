"""Offline desktop UI. Reads only the application's own graphics and manifest."""
import json
import math
import sys
import shutil
import time
from importlib.resources import files

from PySide6.QtCore import Qt, QTimer, QProcess
from PySide6.QtGui import QActionGroup, QCursor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QMenu, QMessageBox, QSystemTrayIcon, QWidget

LABELS = {
    "idle": "آرام · Idle",
    "running-right": "دویدن به راست",
    "running-left": "دویدن به چپ",
    "greeting": "سلام · Greeting",
    "jumping": "پرش · Jumping",
    "error-reaction": "واکنش به خطا",
    "waiting": "منتظر · Waiting",
    "working": "در حال کار · Working",
    "review": "بررسی · Review",
}


class Companion(QWidget):
    def __init__(self):
        super().__init__()
        assets = files("iman_mini").joinpath("assets")
        self.manifest = json.loads(assets.joinpath("manifest.json").read_text())
        atlas = QPixmap(str(assets.joinpath("spritesheet.png")))
        if atlas.isNull() or (atlas.width(), atlas.height()) != (1536, 2288):
            raise RuntimeError("The packaged sprite atlas is missing or invalid")
        self.frames = {
            name: [atlas.copy(col * 192, state["row"] * 208, 192, 208)
                   for col in range(state["frames"])]
            for name, state in self.manifest["states"].items()
        }
        self.look_frames = [atlas.copy(col * 192, row * 208, 192, 208)
                            for row in (9, 10) for col in range(8)]
        self.icon = QIcon(str(assets.joinpath("icon.png")))
        self.setWindowTitle("IMAN MINI AI")
        self.setWindowIcon(self.icon)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint |
                            Qt.WindowType.WindowStaysOnTopHint |
                            Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.state = "idle"
        self.frame = 0
        self.follow = False
        self.sleeping = False
        self.patrol = False
        self.direction = 1
        self.drag_offset = None
        self.local_cursor = None
        self.setMouseTracking(True)
        self.platform_name = QApplication.platformName()
        self.free_position = not self.platform_name.startswith("wayland")
        self.resize(192, 208)
        if self.free_position:
            area = QApplication.primaryScreen().availableGeometry()
            self.move(area.right() - self.width() - 24, area.bottom() - self.height() - 24)
        self.timer = QTimer(self)
        self.timer.setInterval(140)
        self.timer.timeout.connect(self.advance)
        self.tray = None
        self.auto = False
        self.error_until = 0
        self.error_record = None
        self.last_error_poll = 0
        self.event_query = QProcess(self)
        self.event_query.finished.connect(self.receive_event)
        self.activity_timer = QTimer(self)
        self.activity_timer.setInterval(3000)
        self.activity_timer.timeout.connect(self.sample_activity)
        self.menu = self.build_menu()
        if QSystemTrayIcon.isSystemTrayAvailable():
            self.tray = QSystemTrayIcon(self.icon, self)
            self.tray.setToolTip("IMAN MINI AI · MAKE IT SILLY SIMPLE")
            self.tray.setContextMenu(self.menu)
            self.tray.activated.connect(self.tray_activated)
            self.tray.show()
        self.setToolTip("کشیدن برای جابه‌جایی · راست‌کلیک برای منو")
        self.sync_timer()

    def build_menu(self):
        menu = QMenu(self)
        title = menu.addAction("IMAN MINI AI · v0.2.1")
        title.setEnabled(False)
        states_menu = menu.addMenu("حالت حرکت")
        for state in self.frames:
            action = states_menu.addAction(LABELS[state])
            action.triggered.connect(lambda checked=False, name=state: self.set_state(name))
        self.follow_action = menu.addAction("دنبال‌کردن نشانگر")
        self.follow_action.setCheckable(True)
        if not self.free_position:
            self.follow_action.setText("دنبال‌کردن نشانگر روی شخصیت · Wayland")
        self.follow_action.triggered.connect(self.set_follow)
        self.patrol_action = menu.addAction("حرکت روی دسکتاپ")
        self.patrol_action.setCheckable(True)
        self.patrol_action.setEnabled(self.free_position)
        self.patrol_action.triggered.connect(self.set_patrol)
        self.auto_action = menu.addAction("حالت خودکار سیستم · CPU و خطاهای Windows")
        self.auto_action.setCheckable(True)
        self.auto_action.triggered.connect(self.set_auto)
        self.sample_status = menu.addAction("")
        self.sample_status.setVisible(False)
        self.sample_status.setEnabled(False)
        sizes = menu.addMenu("اندازه")
        group = QActionGroup(self)
        group.setExclusive(True)
        for label, scale in (("کوچک", .75), ("معمولی", 1), ("بزرگ", 1.5), ("خیلی بزرگ", 2)):
            action = sizes.addAction(label)
            action.setCheckable(True)
            action.setChecked(scale == 1)
            group.addAction(action)
            action.triggered.connect(lambda checked=False, value=scale: self.set_scale(value))
        self.size_group = group
        self.sleep_action = menu.addAction("Sleep Mode · توقف حرکت")
        self.sleep_action.setCheckable(True)
        self.sleep_action.triggered.connect(self.set_sleep)
        menu.addSeparator()
        self.visibility_action = menu.addAction("مخفی‌کردن / نمایش")
        self.visibility_action.triggered.connect(self.toggle_visibility)
        startup = menu.addMenu("اجرای اختیاری هنگام ورود")
        startup.addAction("فعال‌کردن", lambda: self.configure_startup(True))
        startup.addAction("غیرفعال‌کردن", lambda: self.configure_startup(False))
        menu.addAction("درباره و حریم خصوصی", self.show_about)
        menu.addAction("خروج", self.quit)
        return menu

    def sync_timer(self):
        if self.isVisible() and not self.sleeping:
            self.timer.start()
            if self.auto and not self.activity_timer.isActive():
                self.activity_timer.start()
        else:
            self.timer.stop()
            self.activity_timer.stop()
            if self.event_query.state() != QProcess.ProcessState.NotRunning:
                self.event_query.kill()

    def showEvent(self, event):
        super().showEvent(event)
        self.sync_timer()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.sync_timer()

    def stop_special_modes(self):
        self.follow = False
        self.patrol = False
        self.follow_action.setChecked(False)
        self.patrol_action.setChecked(False)

    def set_auto(self, enabled):
        self.auto = enabled
        self.auto_action.setChecked(enabled)
        self.sample_status.setVisible(enabled)
        if enabled:
            self.patrol = False
            self.patrol_action.setChecked(False)
            import psutil
            psutil.cpu_percent()
            self.error_record = None
            self.error_until = 0
            self.last_error_poll = 0
            self.set_animation("idle")
            self.sample_status.setText("در انتظار اولین نمونهٔ CPU")
        else:
            self.activity_timer.stop()
            if self.event_query.state() != QProcess.ProcessState.NotRunning:
                self.event_query.kill()
        self.sync_timer()

    def sample_activity(self):
        import psutil
        cpu = psutil.cpu_percent()
        self.sample_status.setText(f"CPU: {cpu:.0f}%")
        if self.error_until > time.monotonic():
            self.set_animation("error-reaction")
        elif cpu >= 55:
            self.set_animation("working")
        elif cpu <= 35 or self.state == "error-reaction":
            self.set_animation("idle")

        if (sys.platform == "win32" and time.monotonic() - self.last_error_poll >= 12
                and self.event_query.state() == QProcess.ProcessState.NotRunning):
            self.last_error_poll = time.monotonic()
            executable = shutil.which("powershell.exe")
            if executable:
                query = ("Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2} "
                         "-MaxEvents 1 -ErrorAction Stop | Select-Object -ExpandProperty RecordId")
                self.event_query.start(executable, ["-NoProfile", "-NonInteractive", "-Command", query])
                QTimer.singleShot(8000, self.expire_query)

    def expire_query(self):
        if self.event_query.state() != QProcess.ProcessState.NotRunning:
            self.event_query.kill()

    def receive_event(self, code, status):
        record = bytes(self.event_query.readAllStandardOutput()).strip()
        self.event_query.readAllStandardError()
        if self.auto and code == 0 and record.isdigit():
            if self.error_record is not None and int(record) > self.error_record:
                self.error_until = time.monotonic() + 8
                self.set_animation("error-reaction")
            self.error_record = int(record)

    def set_animation(self, name):
        if name == self.state:
            return
        self.state, self.frame = name, 0
        self.update()

    def set_state(self, name):
        self.set_auto(False)
        self.stop_special_modes()
        self.state, self.frame = name, 0
        self.update()

    def set_follow(self, enabled):
        self.patrol = False
        self.patrol_action.setChecked(False)
        self.follow = enabled
        self.follow_action.setChecked(self.follow)
        self.frame = 0
        self.update()

    def set_patrol(self, enabled):
        self.set_auto(False)
        self.stop_special_modes()
        self.patrol = enabled and self.free_position
        self.patrol_action.setChecked(self.patrol)
        self.state = "running-right" if self.patrol else "idle"
        self.frame = 0
        self.update()

    def set_sleep(self, enabled):
        self.sleeping = enabled
        self.sleep_action.setChecked(enabled)
        if enabled:
            self.stop_special_modes()
            self.state, self.frame = "idle", 0
        self.sync_timer()
        self.update()

    def set_scale(self, scale):
        self.resize(round(192 * scale), round(208 * scale))
        if self.free_position:
            area = self.screen().availableGeometry()
            self.move(max(area.left(), min(self.x(), area.right() - self.width() + 1)),
                      max(area.top(), min(self.y(), area.bottom() - self.height() + 1)))
        self.update()

    def advance(self):
        if self.sleeping:
            return
        if self.follow and (not self.auto or self.state == "idle"):
            local_cursor = self.mapFromGlobal(QCursor.pos()) if self.free_position else self.local_cursor
            if local_cursor is None:
                self.frame = 0
                self.update()
                return
            delta = local_cursor - self.rect().center()
            self.frame = int((math.degrees(math.atan2(delta.x(), -delta.y())) % 360 + 11.25) // 22.5) % 16
        else:
            if self.patrol:
                area = self.screen().availableGeometry()
                right = max(area.left(), area.right() - self.width() + 1)
                next_x = self.x() + 6 * self.direction
                if next_x < area.left() or next_x > right:
                    self.direction *= -1
                next_x = max(area.left(), min(right, self.x() + 6 * self.direction))
                self.move(next_x, max(area.top(), min(self.y(), area.bottom() - self.height() + 1)))
                self.state = "running-right" if self.direction > 0 else "running-left"
            self.frame = (self.frame + 1) % len(self.frames[self.state])
        self.update()

    def paintEvent(self, event):
        frame = self.look_frames[self.frame] if self.follow and (not self.auto or self.state == "idle") else self.frames[self.state][self.frame]
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        painter.drawPixmap(self.rect(), frame)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.patrol = False
            self.patrol_action.setChecked(False)
            self.drag_offset = event.globalPosition().toPoint() - self.pos()
            handle = self.windowHandle()
            if handle:
                handle.startSystemMove()
            event.accept()

    def leaveEvent(self, event):
        self.local_cursor = None
        super().leaveEvent(event)

    def mouseMoveEvent(self, event):
        self.local_cursor = event.position().toPoint()
        if self.free_position and self.drag_offset is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_offset)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.drag_offset = None

    def contextMenuEvent(self, event):
        self.menu.exec(event.globalPos())

    def tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.toggle_visibility()

    def toggle_visibility(self):
        if self.isVisible():
            if self.tray is None:
                QMessageBox.information(
                    self, "IMAN MINI AI",
                    "آیکون کنار ساعت در این محیط در دسترس نیست. برای بازگشت آسان، از Sleep Mode استفاده کن.")
                return
            self.hide()
        else:
            self.show()
            self.raise_()

    def configure_startup(self, enabled):
        from .autostart import set_enabled
        try:
            path = set_enabled(enabled)
        except (OSError, RuntimeError, ValueError) as error:
            QMessageBox.warning(self, "Startup", str(error))
            return
        QMessageBox.information(self, "Startup", ("Enabled\n" if enabled else "Disabled\n") + str(path))

    def show_about(self):
        QMessageBox.information(
            self, "IMAN MINI AI",
            "Iman Farahi | Cloud Security Architecture\nMAKE IT SILLY SIMPLE\n\n"
            "نسخه مستقل آفلاین 0.2.1\n"
            "این نسخه فقط تصاویر و تنظیمات خود برنامه را می‌خواند.\n"
            "حالت خودکار اختیاری، مصرف کلی CPU و در ویندوز شمارهٔ رویداد خطای System را محلی بررسی می‌کند.\n"
            "Sleep Mode حرکت را متوقف می‌کند. طراحی خوابیدن در برنامه توسعه است.\n"
            "حرکت روی دسکتاپ از انیمیشن دویدن فعلی استفاده می‌کند.\n"
            "محیط گرافیکی فعلی: " + self.platform_name)

    def quit(self):
        self.hide()
        self.timer.stop()
        if self.tray:
            self.tray.hide()
        QApplication.quit()


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("IMAN MINI AI")
    app.setOrganizationName("Iman Farahi")
    app.setQuitOnLastWindowClosed(False)
    companion = Companion()
    companion.show()
    return app.exec()
