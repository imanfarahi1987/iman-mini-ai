# Compatibility review

Reviewed 30 November 2026. Documentation support and a test on the user's device are different acceptance stages.

| Target | Available artifact or supported route | Remaining verification |
| --- | --- | --- |
| ChatGPT Work web | Existing custom pet is selected and active. The tool accepted the exact v2 atlas at 1536 × 2288 with 192 × 208 cells | Other clients can have a different upload contract |
| ChatGPT desktop, Windows/macOS | Official floating pet UI supports selecting custom pets and starting chats | Local desktop pets do not automatically sync to web. Local import/selection on the user's app remains |
| Codex CLI | Official /pets or /pet picker in compatible interactive terminals | Custom-pet local installation on the user's CLI remains. Kitty graphics/Sixel or supported iTerm2 required, with tmux/Zellij excluded |
| Codex IDE extension | Official documentation currently describes no pet picker or floating pet overlay | Recheck if the extension changes |
| Independent Windows 11 | Python/PySide6 source installation and ICO icon | Windows hardware, installer, startup launch and signing tests |
| Debian 13 | Python/PySide6 source installation, transparent atlas, user startup entry | Real X11/Wayland session, tray and dependency installation tests |
| Other Linux distributions | Same Python source and graphics | Distribution-specific Qt dependencies and compositor testing |
| OBS Studio | Local HTML + PNG Browser Source, transparent PNG frames, GIF/WebP assets | Script timing and pause logic checked. Browser rendering and OBS application tests remain |
| YouTube | Static PNG avatar and 1920 × 1080 H.264 MP4 demonstration | Channel upload and crop review. A PNG avatar remains static |
| Instagram | Square avatar plus 1080 × 1920 H.264 demonstration intended for editor import | Official help pages require login in this research session. Current upload limits and actual account upload remain unverified |
| LinkedIn | PNG profile image. GIF or MP4 for supported post/media contexts | Profile images accept PNG/JPG and do not support animated GIF profile photos. Actual upload remains |
| Telegram | GIF and silent H.264 MP4 animation files | Telegram Bot API documents these formats. Sending or account setup remains a separate explicit action |
| Personal website | Local HTML/CSS sprite renderer, PNG, animated WebP | Site integration and browser/device testing |
| GitHub | Source project, README, PNG/GIF previews and wheel artifact | Repository creation/publication and remote CI remain |
| Android, future | Reusable pixels and a possible Qt/Python mobile route | Desktop overlay requires special user-granted Android permission and a separate app implementation |
| iOS, future | Reusable pixels and a possible Qt/Python mobile route | Background execution and app UI restrictions require a separate design. A continuously floating desktop-style pet is not an established deliverable |

## Client-specific atlas formats

The public ChatGPT pet upload documentation currently lists transparent PNG/WebP at 1536 × 1872, at most 20 MiB. The connected pet service accepted this project's newer 1536 × 2288 v2 atlas. Both are supplied. Use v1 for a client that explicitly requests the public v1 layout. Preserve v2 for the active pet and its sixteen gaze poses.

The seventeen desired desktop states exceed the nine standard ChatGPT action rows. The future desktop catalog can expand independently while exporting only the rows supported by each ChatGPT client.

## Linux desktop limits

Qt documents that global top-level window positioning is typically unsupported on Wayland. This application disables patrol and global gaze in native Wayland mode and asks the compositor to handle dragging. Stacking hints, tray support and transparency require real desktop testing. X11 also depends on the window manager and compositing configuration.

## Media limits

The PNG master and WebP/PNG frames retain transparency. Standard H.264 demonstration MP4s use a visible dark background. They can be imported into an editor. OBS's local HTML uses the original atlas with transparency and works without a web server or online model.

## Official references

[ChatGPT Pets and Codex CLI](https://learn.chatgpt.com/docs/pets)  
[Qt platform support](https://doc.qt.io/qtforpython-6/overviews/qtdoc-supported-platforms.html)  
[Qt deployment](https://doc.qt.io/qtforpython-6/deployment/index.html)  
[Qt window positioning and Wayland](https://doc.qt.io/qt-6/application-windows.html)  
[Qt translucent QWidget](https://doc.qt.io/qt-6/qwidget.html)  
[OBS Browser Source](https://obsproject.com/kb/browser-source)  
[OBS image sources](https://obsproject.com/kb/image-sources)  
[YouTube branding](https://support.google.com/youtube/answer/10456525)  
[YouTube recommended encoding](https://support.google.com/youtube/answer/1722171)  
[Instagram photo help, login required during review](https://help.instagram.com/1631821640426723)  
[Instagram reel help, login required during review](https://help.instagram.com/1038071743007909)  
[LinkedIn media formats](https://www.linkedin.com/help/linkedin/answer/a564109/)  
[LinkedIn profile photo requirements](https://www.linkedin.com/help/linkedin/answer/a549049/)  
[Telegram animation API](https://core.telegram.org/bots/api#sendanimation)  
[GitHub attachment formats](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files)  
[Android overlay permissions](https://developer.android.com/reference/android/provider/Settings#canDrawOverlays(android.content.Context))  
[iOS background UI lifecycle](https://developer.apple.com/documentation/uikit/preparing-your-ui-to-run-in-the-background)
