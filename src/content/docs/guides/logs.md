---
title: Troubleshooting with logs
description: Find XtMapper diagnostics, persistent log files, and crash-reporting details.
---

If XtMapper fails to start or stops responding to input, open **Logs** from the navigation rail or drawer (on phones, open the navigation menu from the top bar). The dedicated **Logs** screen shows whether public file logging is active, the log directory path, a **Grant access** action when needed, and recent session log files with preview, copy, and share controls.

![XtMapper Logs destination showing active file logging status, log directory path, and recent session logs](../../assets/ui_logs_screen.png)

On Android 11 or later, choose **Grant access** and allow all-files access if you want XtMapper to save log files to shared storage. Return to XtMapper, reproduce the problem, then refresh **Logs** or open the folder shown on screen. Note the time of the incident so you can identify the relevant entries. The app can still run with file logging disabled.

On older Android versions, or when file logging is unavailable, collect diagnostics with [ADB and Logcat](../service-debugging/).

## Persistent log files

Daily log files are written to the fixed folder `XtMapper/Logs` on shared storage (`XtMapper-Debug/Logs` for debug builds). They are user-visible and are enabled from the main screen by allowing All-files access (Android 11+).

The current production logger (`XtLogger`) writes each process role (`app`, `shell`, `shizuku`, `root`) to its own `xtmapper[-role]-YYYY-MM-DD.log` file, wrapped in `SESSION START`/`SESSION END` markers, with bounded size, rotation, and retention. Session metadata also records the detected runtime environment (`Environment.name`, applied by `RemoteServiceShell` and `MainActivity`).

An opt-in coordinator protocol implements one shared `xtmapper-YYYY-MM-DD.log` per date, with a shared daily byte cap, no same-day rollover, and receipt-backed legacy migration. It is not enabled automatically in production; activation and merge acceptance require cross-UID Android exclusion/descriptor-close probes, physical-file telemetry/lifecycle/`END` evidence, and shell-server restart checks.

## Crash reporting (XtCrash)

The target crash-reporting design (not an existing integration in `XtMapper`) separates responsibilities between `XtCrash` and `XtMapper`:

- **`XtCrash`** prepares the canonical crash report, constructs destination URLs (such as GitHub/GitLab issue URLs or email/custom destinations), and exposes the prepared report and URL through its public integration contract.
- **`XtMapper`** handles application logging (`XtLogger`) and session metadata (`Environment.name`), would receive the prepared report and URL from `XtCrash`, and must retain its existing Android reporting fallbacks. `XtMapper` must never reconstruct destination URLs itself.
- Before integrating, contributors must verify that the selected `XtCrash` artifact version supports the required routing and report-action APIs.

When integrating a custom report-action handler with `XtCrash`:

- The handler runs in the separate `:xtcrash_error` process, so it must use class-based/`Serializable` configuration rather than live objects, lambdas, or singletons from the main app process.
- Handler results must distinguish durably accepted, not handled, definite failure before acceptance, and uncertain outcomes (never triggering automatic duplicate reporting on an uncertain handoff).
- The handler performs bounded acceptance work only and never blocks on diagnostic export, browser navigation, or remote submission.
- Destination-specific fallbacks remain intact (no destination → Android Sharesheet; email → email flow; GitHub/GitLab → `XtCrash`-generated issue URL; custom → configured sender). After acceptance (or uncertain acceptance), Android sharing is user-triggered only.
- If a Linux host browser handoff is used, internal status `link_delivered` means only that the URL was handed off to the default-browser mechanism ("Link delivered to the default browser on Linux."), not that a page loaded or an issue was submitted. Diagnostic export status remains independent of browser-handoff status.
