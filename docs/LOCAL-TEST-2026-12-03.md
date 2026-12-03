# Local verification — 2026-12-03

Installed version 0.2.1 successfully using pip in a fresh virtual environment. Executed `QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -v`. Result: **8 tests passed**, 0 failures, 0 errors. Runtime source is unchanged from the recovered package; this publication draft changes documentation and manual CI only.

Coverage: state rendering, mode and size, Wayland gating, movement bounds, sleep/hide timers, per-user autostart enable/disable, Linux escaping and Windows quoting. Qt emitted expected offscreen `does not support raise()` notices.

Not verified: real Debian GUI, Windows GUI, desktop permissions, tray recovery, battery behavior, signed packaging or remote CI. A keyword scan of publication source/docs found no credential values; this is not a comprehensive security audit.
