---
title: Troubleshooting with logs
description: Find XtMapper diagnostics for activation and input problems.
---

If XtMapper fails to start or stops responding to input, scroll to the bottom of the home screen and open **Logs**. The dialog shows whether public file logging is active and where the files are stored.

On Android 11 or later, choose **Grant access** and allow all-files access if you want XtMapper to save log files to shared storage. Return to XtMapper, reproduce the problem, then open the folder shown in **Logs**. Note the time of the incident so you can identify the relevant entries. The app can still run with file logging disabled.

On older Android versions, or when file logging is unavailable, collect diagnostics with [ADB and Logcat](https://github.com/Xtr126/XtMapper/blob/678156e861c4fd21939088a59a7cc8ef15a797af/docs/service-debugging.md).
