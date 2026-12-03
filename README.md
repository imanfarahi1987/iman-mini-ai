# IMAN MINI AI

**Iman Farahi | Cloud Security Architecture**  
**MAKE IT SILLY SIMPLE**

An independent animated desktop companion based on Iman Farahi's existing YouTube mascot. Version 0.2.1 is an offline desktop prototype with reusable character exports.

Enable **System auto mode** from the context menu to check aggregate CPU usage every three seconds. At 55% or above the pet uses Working, and at 35% or below it returns to Idle. On Windows it also checks the newest accessible Critical/Error event in the System log at most every 12 seconds. It uses only the event's record ID, ignores the initial baseline, and shows Error for eight seconds when a newer record appears. No event messages or personal files are collected, and nothing is sent over the network. Sleep and hiding pause sampling. Linux currently supports the CPU reaction.

## Included in this repository

- Python/PySide6 application, packaged runtime character assets, tests and manual-only CI.
- Documentation for installation, architecture, security and compatibility.
- An experimental offline desktop companion, not a conversational AI assistant.

The full private delivery also contains media exports and production artifacts. Those are excluded here to keep this source repository small. No native EXE/DEB installer is supplied.

## Install on Debian 13

Extract the project archive and open a terminal in the project directory.

```bash
sudo apt update
sudo apt install python3-venv libegl1 libgl1 libxkbcommon0 libxcb-cursor0
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python -m iman_mini
```

Use the right-click menu to select an animation, resize, pause, move or configure startup. Native Wayland keeps cursor tracking within the pet window and disables automatic desktop movement. The compositor controls stacking and drag support. X11/Xorg can provide more predictable positioning when available.

## Install on Windows 11

Install Python 3.10 or newer, extract the project, and open PowerShell in its directory.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m iman_mini
```

These are source installation instructions. Signed Windows installers and a Debian .deb package require native build and desktop testing.

## Optional automatic startup

The environment used for registration must remain installed at the same path.

Linux

```bash
.venv/bin/python -m iman_mini.autostart enable
.venv/bin/python -m iman_mini.autostart status
.venv/bin/python -m iman_mini.autostart disable
```

Windows

```powershell
.\.venv\Scripts\python.exe -m iman_mini.autostart enable
.\.venv\Scripts\python.exe -m iman_mini.autostart disable
```

Registration creates only this application's per-user startup entry. Enabling it is an explicit action. Installing the package alone does not enable startup.

## Development and checks

```bash
python -m pip install .
QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -v
python -m pip wheel --no-deps --wheel-dir dist .
```

On PowerShell, set `$env:QT_QPA_PLATFORM="offscreen"` before running tests. The test suite covers state rendering, Sleep Mode, hidden-window timers, movement bounds, mode switches, Wayland feature gating and startup entry handling. A manual-only GitHub Actions workflow is supplied for Linux and Windows. It has not been run on GitHub. It will not start automatically on a push.

Runtime dependencies are PySide6-Essentials and psutil. The runtime character assets are included. Original asset-production tools and private QA traces are excluded from this publication draft.

## Verification and release status

The Linux offscreen suite passed. Windows hardware, Debian desktop integration, native Wayland/X11 behavior, system tray recovery and battery behavior need real desktop verification. Offscreen checks cannot establish real desktop compatibility, battery impact or OS security.

Read `docs/ROADMAP.md`, `docs/COMPATIBILITY.md`, `docs/SECURITY.md` and `docs/RIGHTS.md` before extending or distributing the project. Real desktop validation and a final source license decision remain future work.

## Publication status and attribution

**Experimental source publication; no packaged GitHub release.** This project was prepared for Iman Farahi with AI assistance for code, artwork and documentation. Do not infer independently demonstrated engineering mastery from generated code. See `docs/PROVENANCE.md` and `docs/RELEASE-REVIEW.md`.

No open-source license is granted. All project rights are reserved unless separately licensed. `docs/LICENSE-PROPOSAL.md` is a proposal only. Personal likeness, mascot graphics, name and brand are not covered by the proposed code license.

Brand: [Instagram](https://www.instagram.com/i.farahi/) · [YouTube](https://www.youtube.com/@ImanFarahiCloudSec) · [Telegram](https://t.me/far_amooz)
