# Documentation screenshots

Use a dedicated Waydroid test session and an XtMapper build containing [PR #237](https://github.com/Xtr126/XtMapper/pull/237). Record the APK revision, Waydroid image, density, and resolution so follow-up captures can use the same setup. Use English and keep the theme, orientation, and display size consistent across Android captures. Use a sample profile with generic labels and bindings. Close unrelated notifications and apps before capturing.

## Android UI

On the Waydroid host, use ADB with the running Waydroid session. Run `adb devices -l` and identify the device serial. Open the target screen, let the UI settle, then capture it from the docs checkout. This command also works from a shell on the host over SSH.

```sh
python3 scripts/capture-screenshot.py --serial DEVICE_SERIAL /tmp/xtmapper-shots/settings_config.png
```

The script uses Android's screenshot command and reports the image size. Review the staged PNG before copying it to `src/content/assets/`. For an existing image, keep its filename and update its alt text if needed. For a new image, add the Markdown reference in the associated section when you add the asset.

| Asset | Page | State to capture |
| --- | --- | --- |
| `settings_config.png` | Auto profiling | Configuration settings with **Disable auto profiling** visible |
| `settings_mouse_aim.png` | Aiming mode | Mouse Aim gear dialog with **Apply non linear scaling** visible |
| `shift_key_editor.png` | Shift Key controls | Two Shift Key markers with the connection between them visible |
| `settings_shortcuts.png` | Shortcuts | **Settings** destination showing interactive **Keyboard Shortcuts** (**Pause / Resume**, **Launch Editor**, **Switch Profile**, **Mouse Aim Key**) |
| `settings_tuning.png` | Tuning | Tuning settings with the current control labels and values |
| `waydroid_startup_command.png` | Waydroid overview | Detected Waydroid mode with the launcher open and **Copy command** visible |
| `waydroid_rebind_profile.png` | Waydroid overview | **Rebind a copy** flow with a sample binding selected after pressing and releasing a physical key |
| `activation_service.png` | Waydroid overview | **Home** destination showing **Active** + Waydroid input mode + navigation rail/drawer (pending refresh for active state) |
| `ui_home_adaptive.png` | Activation | **Home** destination showing **Stopped**/**Active** hero card, **Environment** card, and permanent navigation drawer |
| `activation_notification.png` | Activation | Expanded XtMapper notification showing **Stop service** |
| `auto_profile_picker.png` | Auto profiling | Automatic profiling enabled and a sample foreground app with multiple profiles and no designated default |
| `ui_profiles_adaptive.png` | Auto profiling | **Profiles** destination on large screen (permanent navigation drawer + adaptive two-pane list-detail layout) |
| `ui_logs_screen.png` | Troubleshooting with logs | **Logs** destination showing `XtLogger` status, log directory path, and recent session logs |
| `ui_virtual_desktop.png` | Virtual Desktop (pending capture) | **Desktop** destination showing Compound toggle and launch button |

The capture command can follow UI Automator navigation if the screens become part of a device test. Keep physical key rebinding and Wayland focus transitions as device steps so they use real compositor input.

> **Adaptive navigation UI captures:** `ui_home_adaptive.png`, `ui_profiles_adaptive.png`, `ui_logs_screen.png`, and `settings_shortcuts.png` have been captured from a Waydroid session running the `feat/adaptive-nav-ui` debug APK. `activation_service.png` (active service state), `settings_config.png`, `settings_tuning.png`, and `ui_virtual_desktop.png` remain queued for follow-up refresh.

## Host compositor

Use the host screenshot tool from the Wayland session to capture the native Waydroid window. With a sample profile mapped, capture the full Waydroid window in a clean workspace and stage it as `waydroid_native_capture.png` for the overview. The transparent capture overlay is intended to be invisible. Use the Android launcher and rebinding images to illustrate the visible setup steps.

Capture the legacy fullscreen example with `cage_xtmapper.sh` and a compatible XtMapper release as `Screenshot_KDE_Plasma_cage-xtmapper_fullscreen.png`. Refresh the Bliss OS VM and Termux screenshots in their own Bliss OS session.

After updating the assets and references, run `pnpm build` and inspect the affected pages at desktop and mobile widths.
