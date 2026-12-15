---
title: Touchpad Input
description: Configure how XtMapper handles physical touchpad input in Disabled, Direct, and Relative modes.
---

Touchpad input was added in v2.1.1 and is configured in **Settings** → **Touchpad Input**.

## Modes

XtMapper supports three touchpad modes. **Disabled** is the default when no preference is saved.

| Mode | Virtual device | Physical touchpad behavior |
| --- | --- | --- |
| **Disabled** (default) | None | Not grabbed; Android's built-in touchpad handling stays active |
| **Direct** | `x-virtual-touch` | Exclusively grabbed (`EVIOCGRAB`); mapped as an absolute touchscreen |
| **Relative** | `x-virtual-mouse` | Exclusively grabbed (`EVIOCGRAB`); emulated as a relative mouse |

### 1. Disabled mode
- **Select**: Open **Settings** -> **Touchpad Input** -> **Disabled**, then start XtMapper pointer.

Native touchpad handling is off. While XtMapper's pointer service is running, no virtual touchpad or mouse device is created, the physical touchpad is not grabbed, and Android's built-in touchpad handling continues to work normally.

### 2. Direct mode
- **Select**: Open **Settings** -> **Touchpad Input** -> **Direct**, then start XtMapper pointer.

When the pointer service starts, XtMapper exclusively grabs the physical touchpad (`EVIOCGRAB`) and creates a virtual touchscreen device (`x-virtual-touch`) supporting absolute coordinates (`ABS_X`/`ABS_Y`), `BTN_TOUCH`, and multi-touch (`ABS_MT_*`).

- The touchpad behaves like an absolute touchscreen surface mapped across the display, letting you play games with multi-touch support.
- This mode works best if you already have an external mouse plugged in.
- Enable **Show taps** (Show touches) in Android Developer options for visual feedback.
- Stopping the pointer service removes `x-virtual-touch` and restores normal touchpad behavior.

### 3. Relative mode
- **Select**: Open **Settings** -> **Touchpad Input** -> **Relative**, then start XtMapper pointer.

When the pointer service starts, XtMapper exclusively grabs the physical touchpad (`EVIOCGRAB`) and creates a virtual mouse device (`x-virtual-mouse`) exposing relative motion (`REL_X`/`REL_Y`) and mouse buttons (`BTN_MOUSE`, `BTN_RIGHT`, `BTN_MIDDLE`).

- Swiping moves the pointer relative to its previous position without jumping when you lift and reposition your finger.
- Left and right clicks map to `BTN_MOUSE` and `BTN_RIGHT`. Middle-click (`BTN_MIDDLE`) is only available if your touchpad hardware advertises it.
- Stopping the pointer service removes `x-virtual-mouse` and restores normal touchpad behavior.

Switching between modes or stopping the pointer service cleanly tears down the previous virtual device before applying the new mode.

## Requirements and limitations

- **Device permissions**: **Direct** and **Relative** modes require read access to the touchpad event device (`/dev/input/event*`) and write access to `/dev/uinput`. Permissions vary by device and ROM, so root is not universally required. On some setups, an unprivileged shell (`uid=2000`) can read the touchpad event node (for example, via the `input` group) but cannot open `/dev/uinput` for writing (for example, when owned by `uhid:uhid`), in which case elevated permissions or root are needed.
- **Wayland**: Wayland clients disable native touchpad handling.

## Troubleshooting

You can verify whether XtMapper created the expected virtual device while the pointer service is active:

```sh
adb shell getevent -lp

```

* **Direct mode**: `x-virtual-touch` should appear in the device list.
* **Relative mode**: `x-virtual-mouse` should appear in the device list.
* **Disabled mode**: Neither `x-virtual-touch` nor `x-virtual-mouse` should appear.

While **Direct** or **Relative** mode is active, running `getevent -lt /dev/input/event<N>` against the physical touchpad will not print ungrabbed events because XtMapper holds `EVIOCGRAB` until the pointer service stops.

To capture diagnostic logs while reproducing an issue, run:

```sh
adb logcat -v threadtime \
  'xtmapper-evdev:V' 'xtmapper-mouse-lifecycle:V' 'XtMapperMouse:V' \
  'TouchPointer:V' 'InputReader:V' 'AndroidRuntime:E' '*:S'

```

If your touchpad does not work as expected, please file an issue on GitHub with the output of `getevent -lp` and the relevant logcat output.
