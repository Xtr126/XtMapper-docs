---
title: Virtual Desktop (Compound)
description: Host apps inside XtMapper with in-window keymapping on Android 12+ and Droidloom.
---

Virtual Desktop embeds XtMapper's shared [Compound-desktop](https://github.com/Xtr126/Compound-desktop) environment directly inside XtMapper so apps run on virtual displays inside a desktop Activity.

Because input is captured directly on the focused hosted window through standard Android `KeyEvent`, `MotionEvent`, and pointer-capture APIs rather than reading `/dev/input/event*` or drawing system overlays, Virtual Desktop works without `SYSTEM_ALERT_WINDOW` and on restricted environments such as [Droidloom](https://github.com/Xtr126/XtMapper/issues/257).

## Prerequisites

- **Android 12 (API 31) or newer.**
- **Privileged display/input access** via one of XtMapper's supported backends:
  - Root access (`su`),
  - Authorized [Shizuku](https://shizuku.rikka.app/),
  - System-app installation, or
  - XtMapper's ADB `app_process` shell launcher (`RemoteServiceShell`).
- **No overlay permission required:** Virtual Desktop renders the hosted app, in-window virtual cursor, Controls HUD, and Keymap Editor inside XtMapper's own window hierarchy.
- A build with **[XtMapper PR #275](https://github.com/Xtr126/XtMapper/pull/275)** - **version 3.0.0 or newer**

## Getting Started

On builds with the adaptive navigation UI (**[XtMapper PR #291](https://github.com/Xtr126/XtMapper/pull/291)** or newer), open the **Desktop** (Virtual Desktop) destination from the navigation bar, rail, or drawer. On earlier **3.0.0+** builds that predate the adaptive navigation UI, use the Virtual Desktop controls on the main home screen.

- **Launch profiles in Virtual Desktop:** Turn this toggle on if you want tapping **Launch** on any profile card to open its target app **maximized** inside Virtual Desktop with that profile automatically active.
- **Open Desktop:** Opens the full Virtual Desktop workspace. Apps opened from the Start menu open in normal draggable and resizable floating windows.

## Window & Keymapping Controls

Every hosted window includes XtMapper controls in its titlebar alongside minimize, maximize/restore, fullscreen, and close:

- **Toggle keymapping:** Pause or resume keymapping for that window while leaving key/mouse passthrough active when paused.
- **Switch profile:** Pick another profile for the app, switch to `Default`, or create a new app-specific profile. Newly opened windows automatically use the app's designated profile if one exists.
- **Edit keymap:** Opens XtMapper's Keymap Editor **directly inside the window** scaled to that window's exact viewport size.
- **In-window Controls HUD:** When **Show controls** is enabled in settings, control hints render transparently inside the window over the app surface without blocking touch input.
- **Unmapped key passthrough:** Only keys and shortcuts bound in the active profile are intercepted; unmapped keys pass straight through to the app so text input works normally.

## Fullscreen Mode

Click the **Fullscreen** button on any hosted window's titlebar to hide the titlebar, resize borders, and taskbar so the app fills the entire Virtual Desktop Activity.

To exit fullscreen and return to your previous maximized or floating window bounds:

- Press **`F11`**,
- **Swipe down** from the top edge of the screen, or
- Move the mouse pointer to the **top edge** to reveal the auto-hiding exit bar and click **Exit fullscreen**.

## Limitations & Droidloom Compatibility

- **Mouse Aim requires pointer capture:** Relative mouse-aim / camera rotation uses `View.requestPointerCapture()`. On compositors or hosts that do not grant pointer capture (such as current Droidloom releases without Wayland relative-pointer / pointer-constraints support), activating Mouse Aim exits cleanly and notifies you with a toast, while keyboard mapping, direct touch, mouse clicks, and scroll wheel continue working normally.
- **Touchscreen and stylus passthrough:** Touch gestures pass directly through to the hosted app whenever they do not originate from a mapped mouse event.
