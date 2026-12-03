# Architecture

The desktop renderer runs independently of ChatGPT. Artwork is shared through an atlas and a JSON manifest. Platform-specific startup registration has its own module. Future inference and integrations enter through explicit adapters.

| Layer | Present implementation | Extension boundary |
| --- | --- | --- |
| Visual identity | Generated source pixels, PNG atlas, JSON frame definitions | Add separately reviewed animation strips |
| Desktop UI | PySide6 Qt Widgets, one transparent window, cached frames | Text panel and notifications |
| Animation | Nine states and sixteen gaze cells, one 140 ms timer | Dedicated new states with explicit frame definitions |
| Platform integration | Per-user Linux and Windows startup, optional tray | Native installers and OS-specific acceptance testing |
| Inference | Planned | Local Ollama first, optional online provider |
| Personal data | Planned | Explicitly selected local data and bounded permissions |
| Tools | Planned | Separate consent per integration and per sensitive action |

PySide6-Essentials 6.12.0 is selected for this prototype. It provides the required Qt Core, GUI and Widgets modules without the larger Addons distribution. The installed dependency version is pinned. Release engineering should lock platform-specific wheel hashes.

Qt has desktop deployment tooling and mobile deployment routes. Each target requires its own acceptance work. A Python wheel provides source installation, while native installers require platform builds.

The earlier PyQt5 Debian prototype remains a prior working milestone. The new prototype uses PySide6 to align with Qt's official Python bindings and evaluate its licensing options. Distribution obligations are recorded in RIGHTS.md.

The runtime caches atlas cells at startup and repaints at approximately seven frames per second. Hidden and sleeping windows stop the animation timer. Patrol and cursor tracking are optional. Wayland global positioning features are disabled at runtime. A system tray is used only when Qt reports availability. Hiding is declined when recovery through a tray would be unavailable.

Future inference will run outside the GUI event loop with cancellation and bounded request duration. A local model can use substantially more RAM, CPU, GPU and battery than the character renderer. Its resource budget will be measured separately.

The initial local AI adapter should accept only typed user messages. File access, microphone access, monitoring and tool execution each require a separate permission boundary. Credentials belong in OS credential storage. Personal and organizational information stays outside source control.

Official references  
[Qt for Python](https://doc.qt.io/qtforpython-6/)  
[Desktop and mobile deployment](https://doc.qt.io/qtforpython-6/deployment/index.html)  
[Wayland positioning limitations](https://doc.qt.io/qt-6/application-windows.html)  
[Ollama API](https://docs.ollama.com/api/introduction)
