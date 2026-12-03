# Roadmap and acceptance evidence

Progress is the count of completed acceptance milestones divided by the four milestones defined for each phase. Percentages describe this project's checklist. They are independent of time or engineering effort and will be recalculated when scope changes.

| Phase | Completed | Progress | Evidence and remaining work |
| --- | --- | --- | --- |
| 1 Character and Pet | 4 of 4 | 100% | Source reference selected, canonical character created, v2 atlas validated, custom pet created and active |
| 2 Graphic delivery | 2 of 4 | 50% | Existing animations inventoried and reusable assets exported. Full seventeen-state artwork and final visual review of that expanded set remain |
| 3 Desktop companion | 2 of 4 | 50% | Working source implementation and automated/offscreen tests. Real Windows/Debian acceptance and native installers remain |
| 4 AI | 0 of 4 | 0% | Local text adapter, permission/cost UI, online adapter and multilingual voice acceptance all remain |
| 5 Personal and brand integration | 1 of 4 | 25% | Local OBS/website renderer completed. Learning/reminders, optional system metrics, and scoped Aegis integrations remain |
| 6 Professional release | 1 of 4 | 25% | Structured source/docs/tests delivered. License/dependency clearance, native release pipeline execution, and GitHub publication remain |

Eight desktop tests passed in a Linux offscreen environment. The native Wayland gating test uses a simulated platform name. It validates application behavior, while actual compositor behavior remains a hardware acceptance item. The local overlay script passed checks for frame progression, reduced motion and hidden-page pause. Browser rendering and the OBS application test remain pending because the browser executable was unavailable and its download returned HTTP 403.

The CI configuration prepares Windows and Linux checks. It has not executed in GitHub. The wheel is a Python installation artifact. Windows EXE/MSI and Debian DEB releases remain separate deliverables.

## Next authorized development order

1. Verify the independent prototype on Iman's Debian desktop, then Windows 11. Record compositor, Python version, tray recovery, dragging, sizes, pause, startup and measured resource usage.
2. Build dedicated Walking, Sleeping and Speaking artwork using the approved reference and generation/QA pipeline.
3. Add the remaining requested animation states in small reviewed groups.
4. Add a typed-text Ollama adapter with explicitly selected local models, timeouts, cancellation and a visible local/cloud indicator.
5. Add an optional online provider after the provider, data scope and cost have been shown.
6. Add Persian, English and German text/voice workflows with explicit microphone authorization.
7. Add Pomodoro, user-entered tasks and reminders, learning progress and optional CPU/RAM/Disk/Network metrics.
8. Add explicitly scoped AegisSOC AI, AegisVirt and selected IT-tool connectors.
9. Complete the release review, execute native builds, test installers and publish the selected GitHub release.

Desktop software and model inference will have separate resource budgets. Profile the character before claiming a low-CPU, low-RAM or battery target has been achieved. Future local models can dominate power and memory use.

This project proceeds in short deliverable batches around the user's existing learning and work schedule. No recurring work, paid API usage or background collection is enabled by this roadmap.

## Future feature acceptance

| Feature group | Acceptance requirement |
| --- | --- |
| Local AI and Ollama | Explicit model selection, loopback endpoint, verified offline mode, bounded requests, cancel support |
| Online AI | Provider and cost disclosure, explicit request consent, scoped text only by default |
| Voice | Visible microphone state, opt-in capture, clear retention and processing choice |
| Reminders and Pomodoro | User-entered schedule, timezone handling, easy pause and disable |
| Learning and tasks | Explicitly created records, reviewable local storage, export/delete |
| System metrics and alerts | Opt-in collection, defined metrics, sampling interval and local retention |
| IT tools and Aegis projects | Per-connector permission, read-only initial scope and reviewable actions |
| Mobile | Separate platform prototype and resource/permission acceptance |
