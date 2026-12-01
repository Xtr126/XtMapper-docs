---
title: Touchpad
description: Touchpad specifics for Waydroid.
---
[Direct touch mode](../../features/touchpad_input/) requires `uinput`, which is unavailable in the Waydroid container. As a workaround, replace `ID_INPUT_TOUCHPAD` with `ID_INPUT_TOUCHSCREEN` in the udev database:
```bash
 sudo find /run/udev -type f -exec sed -i 's/ID_INPUT_TOUCHPAD/ID_INPUT_TOUCHSCREEN/g' {} \;
```
To revert:
```bash
 sudo find /run/udev -type f -exec sed -i 's/ID_INPUT_TOUCHSCREEN/ID_INPUT_TOUCHPAD/g' {} \;
```
On Plasma, you can enable "Touch points" from System Settings > Window Management > Desktop effects to visualize touches.
