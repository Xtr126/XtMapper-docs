---
title: Touchpad
description: Touchpad specifics for Waydroid.
---
[Direct touch mode](../../features/touchpad_input/) requires `uinput`, which is unavailable in the Waydroid container. The native launcher captures keyboard and pointer events from your compositor. The host determines how touchpad movement appears as pointer input.

## Legacy touchpad workaround

With the [legacy Cage setup](../1-overview/#legacy-cage-setup), the workaround reclassifies touchpads as touchscreens in the host udev database. Use it only on a host without dedicated touchscreens, since the revert command reclassifies all touchscreens as touchpads.

To apply the workaround, run this in a host terminal.
```bash
 sudo find /run/udev -type f -exec sed -i 's/ID_INPUT_TOUCHPAD/ID_INPUT_TOUCHSCREEN/g' {} \;
```
To revert:
```bash
 sudo find /run/udev -type f -exec sed -i 's/ID_INPUT_TOUCHSCREEN/ID_INPUT_TOUCHPAD/g' {} \;
```
On Plasma, you can enable "Touch points" from System Settings > Window Management > Desktop effects to visualize touches.
