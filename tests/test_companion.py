"""Regression checks for real atlas geometry, UI modes, and startup behavior."""
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PySide6.QtWidgets import QApplication
from iman_mini.app import Companion
from iman_mini import autostart


class CompanionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.pet = Companion()
        self.pet.show()
        self.app.processEvents()

    def tearDown(self):
        self.pet.timer.stop()
        self.pet.close()
        if self.pet.tray:
            self.pet.tray.hide()

    def test_every_state_renders_and_has_expected_frames(self):
        self.assertEqual([len(value) for value in self.pet.frames.values()], [6,8,8,4,5,8,6,6,6])
        self.assertEqual(len(self.pet.look_frames),16)
        for name,frames in self.pet.frames.items():
            self.pet.set_state(name)
            for _ in frames:
                self.pet.advance()
                self.app.processEvents()
                self.assertFalse(self.pet.grab().isNull())

    def test_sleep_and_hide_stop_animation_timer(self):
        self.assertTrue(self.pet.timer.isActive())
        self.pet.set_sleep(True)
        frame=self.pet.frame
        self.pet.advance()
        self.assertEqual(frame,self.pet.frame)
        self.assertFalse(self.pet.timer.isActive())
        self.pet.set_sleep(False)
        self.assertTrue(self.pet.timer.isActive())
        self.pet.hide()
        self.assertFalse(self.pet.timer.isActive())
        self.pet.show()
        self.assertTrue(self.pet.timer.isActive())

    def test_mode_switches_and_size(self):
        self.pet.set_follow(True)
        self.pet.advance()
        self.assertTrue(0 <= self.pet.frame < 16)
        self.pet.set_state("greeting")
        self.assertFalse(self.pet.follow)
        self.pet.set_scale(1.5)
        self.assertEqual((self.pet.width(),self.pet.height()),(288,312))

    def test_patrol_stays_on_available_screen(self):
        self.pet.set_patrol(True)
        area=self.pet.screen().availableGeometry()
        self.pet.move(area.right()-self.pet.width()+1,area.top())
        for _ in range(20):
            self.pet.advance()
            self.assertGreaterEqual(self.pet.x(),area.left())
            self.assertLessEqual(self.pet.x()+self.pet.width()-1,area.right())
        self.assertEqual(self.pet.direction,-1)

    def test_native_wayland_disables_global_position_features(self):
        with patch.object(QApplication,"platformName",return_value="wayland"):
            pet=Companion()
            try:
                self.assertTrue(pet.follow_action.isEnabled())
                self.assertFalse(pet.patrol_action.isEnabled())
                pet.set_patrol(True)
                self.assertFalse(pet.patrol)
                pet.set_follow(True)
                self.assertTrue(pet.follow)
            finally:
                pet.timer.stop()
                if pet.tray:
                    pet.tray.hide()
                pet.close()


class StartupTests(unittest.TestCase):
    def test_enable_disable_use_only_app_startup_file(self):
        with tempfile.TemporaryDirectory() as folder:
            target=Path(folder)/"startup/iman-mini-ai.desktop"
            with patch.object(autostart,"startup_path",return_value=target):
                autostart.set_enabled(True)
                self.assertIn("-m iman_mini",target.read_text())
                autostart.set_enabled(False)
                self.assertFalse(target.exists())

    def test_windows_paths_with_spaces_and_metacharacters_are_quoted(self):
        result=autostart.startup_content("C:\\Users\\Iman & Family\\venv\\python.exe","win32")
        self.assertIn('"C:\\Users\\Iman & Family\\venv\\python.exe" -m iman_mini',result)
        self.assertIn("DisableDelayedExpansion",result)

    def test_linux_desktop_exec_escapes_percent(self):
        result=autostart.startup_content('/tmp/Iman % test/python',"linux")
        self.assertIn('Exec="/tmp/Iman %% test/python" -m iman_mini',result)


if __name__ == "__main__":
    unittest.main()
