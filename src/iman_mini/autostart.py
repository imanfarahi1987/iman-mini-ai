"""Explicit, per-user startup registration. Importing does not modify settings."""
import argparse
import os
import sys
from pathlib import Path


def startup_path():
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA")
        if not appdata:
            raise RuntimeError("APPDATA is unavailable")
        return Path(appdata) / "Microsoft/Windows/Start Menu/Programs/Startup/IMAN-MINI-AI.cmd"
    if sys.platform.startswith("linux"):
        config = Path(os.environ.get("XDG_CONFIG_HOME", str(Path.home() / ".config")))
        return config / "autostart/iman-mini-ai.desktop"
    raise RuntimeError("Autostart is implemented for Windows and Linux")


def startup_content(executable=None, platform=None):
    executable = executable or sys.executable
    platform = platform or sys.platform
    if platform == "win32":
        # The launcher lives in a venv so dependencies remain available.
        pythonw = Path(executable).with_name("pythonw.exe")
        launcher = str(pythonw if pythonw.exists() else executable)
        if any(character in launcher for character in ('"', '\n', '\r')):
            raise ValueError("Unsupported quote or newline in interpreter path")
        command = '"' + launcher + '" -m iman_mini'
        return "@echo off\r\nsetlocal DisableDelayedExpansion\r\n" + command.replace("%", "%%") + "\r\n"
    if any(character in executable for character in ('\n', '\r')):
        raise ValueError("Unsupported newline in interpreter path")
    argument = executable.replace("\\", "\\\\").replace('"', '\\"')
    argument = argument.replace("`", "\\`").replace("$", "\\$").replace("%", "%%")
    return (
        "[Desktop Entry]\nType=Application\nName=IMAN MINI AI\n"
        'Exec="' + argument + '" -m iman_mini\n'
        "Terminal=false\nX-GNOME-Autostart-enabled=true\n"
    )


def set_enabled(enabled):
    path = startup_path()
    if enabled:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(startup_content(), encoding="utf-8")
    else:
        path.unlink(missing_ok=True)
    return path


def main():
    parser = argparse.ArgumentParser(description="Configure optional IMAN MINI AI startup")
    parser.add_argument("action", choices=["enable", "disable", "status"])
    action = parser.parse_args().action
    if action == "status":
        print("enabled" if startup_path().exists() else "disabled")
    else:
        print(set_enabled(action == "enable"))


if __name__ == "__main__":
    main()
