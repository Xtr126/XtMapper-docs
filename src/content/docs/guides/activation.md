---
title: Activation
description: Start or stop the XtMapper service using root, Shizuku, or ADB.
---
If you're running XtMapper in Waydroid, use the [Waydroid setup guide](../../waydroid/1-overview/).

## Start and stop the service

On a rooted device, open the **Home** destination in XtMapper, choose **Root**, and turn on the service switch. Grant the requested permissions if prompted. The **Home** screen displays a hero status card showing **Active** or **Stopped** alongside an **Environment** summary card, and a persistent status pill (or status dot on the navigation rail) stays visible across destinations.

![XtMapper Home destination showing the service status hero card, Input Mode selector, Environment card, and navigation drawer](../../assets/ui_home_adaptive.png)

While the service is running, tap the XtMapper notification to open the editor for the active profile. To stop mapping, turn off the service switch, press `Ctrl+Shift+S` on desktop keyboards, or use **Stop service** on the notification.

![Expanded XtMapper notification showing the active profile and Stop service action](../../assets/activation_notification.png)

## Start or stop from Quick Settings

After setting up the app, open Android's Quick Settings, edit the tiles, and add **XtMapper**. Tap the tile to start mapping with the selected profile or stop the running service. To choose a different profile while mapping, use the [Switch profile shortcut](../../settings/shortcuts/).

## Activation using command

Open XtMapper once after installation or an update to generate the startup script for the installed APK. From a [root shell](../../blissos/termux/), run the script.

```bash
sh /sdcard/Android/data/xtr.keymapper/files/xtMapper.sh
```

On Android environments that allow shell activation, you can also run the script over ADB from your computer.

```bash
adb shell sh /sdcard/Android/data/xtr.keymapper/files/xtMapper.sh
```

For debug builds, use `xtr.keymapper.debug` in the script path.

:::note[Alternate method]  
```bash
/system/bin/app_process -Djava.library.path=$(echo /data/app/*/xtr.keymapper*/lib/x86_64) -Djava.class.path=$(echo /data/app/*/xtr.keymapper*/base.apk) / xtr.keymapper.server.RemoteServiceShell
```
Use the above command if your OS has storage issues and XtMapper can't write the script to storage.  
Add `--no-auto-launch` to override the default behavior of launching the app.  
Add `--no-logcat` to disable logcat output.
:::

## Non-rooted devices

Install and start [Shizuku](https://shizuku.rikka.app/), then select **Shizuku (ADB)** on the **Home** destination in XtMapper. Authorize XtMapper when prompted, then turn on the service switch.

## Why activate?
In Android, for security reasons user apps are not allowed to access system APIs required for injecting motion (touch) events. Or to read raw input events from the kernel's evdev.  
The script executes Xtmapper remote service with higher privileges (adb shell / root).  
The user app (XtMapper) communicates with remote service through Android binder/AIDL interface for IPC.
