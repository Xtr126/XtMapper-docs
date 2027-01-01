---
title: Auto profiling
description: Switch keymap profiles automatically based on the foreground app.
---

## Enable automatic switching

Open XtMapper settings and turn off **Disable auto profiling**. While the service is running, XtMapper checks the foreground app about every five seconds and switches to its designated profile. If the app has profiles but no designated profile, XtMapper prompts you to choose one. For an app with no profiles, it can prompt you to create one.

![XtMapper advanced settings with Disable auto profiling and Touch Coordinate Jitter controls visible](../../assets/settings_config.png)

## Choose profiles manually

**Disable auto profiling** is on by default. In this mode, starting an enabled profile associated with an app can also open that app. With automatic switching enabled, open the app yourself to trigger profile selection.

You can assign a [Switch profile shortcut](../../settings/shortcuts/) to choose a profile while an app is running. To manage or enable a disabled profile, open the **Profiles** destination—on screens 600dp and wider it uses an adaptive two-pane list-detail layout, and on compact phone screens it navigates from the profile list to a dedicated detail view.

![XtMapper Profiles destination in an adaptive two-pane list-detail layout](../../assets/ui_profiles_adaptive.png)

