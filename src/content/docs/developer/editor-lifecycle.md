---
title: Editor save lifecycle
description: How the keymap editor is launched, how it persists component positions, and resize/animation timing notes.
---

This note describes how the keymap editor is launched and when it persists component positions.
The resize and animation interaction below is a potential timing issue to verify, not a confirmed
root cause of components being saved at `(0,0)`.

## Launch paths

- **MainActivity:** `MainActivity.startEditor()` starts `EditorActivity` with the selected profile
  extra. `EditorActivity.onCreate()` creates an `EditorUI` in `START_EDITOR` mode and calls
  `open()`, which attaches the editor view and calls `loadKeymapAndObserveSizeChanges()`.
- **Notification:** `TouchPointer` uses the `editorOverlay` setting to choose how the editor is
  presented: as an application overlay through `EditorService`, or as an Activity through
  `EditorActivity`. Both the Activity and Service `PendingIntent`s include `selectedProfile`;
  `EditorService.onStartCommand()` falls back to `TouchPointer.currentSelectedProfile` and then
  `Default` only when that extra is absent.
- **Keyboard shortcut:** `KeyEventHandler.handleKeyboardShortcuts()` calls
  `IRemoteServiceCallback.launchEditor()`, implemented by `TouchPointer` to start `EditorService`
  with the selected profile extra. `EditorService` uses the same `editorOverlay` setting to present
  the editor as an application overlay or forward to `EditorActivity`.

## Save and orientation-reload paths

`EditorUI.saveKeymap()` serializes each editor component's data with `toConfigLine()` and stores
the resulting profile with the current key-container dimensions.

1. **`closeEditor()` (persists to storage):** Calls `saveKeymap()` whenever the editor is in
   `START_EDITOR` mode, then tears down the editor UI: it unregisters listeners, destroys the
   settings view, removes the editor view, and invokes the `onEditorClosed()` callback that
   finishes the Activity or stops the editor service. The Save menu action starts this teardown,
   and `EditorActivity.onDestroy()` also calls `closeEditor()` if its editor is still present.
   `closeEditor()` is not a reversible hide operation.
2. **`loadKeymapAndObserveSizeChanges()` (in-memory orientation reload):** Installs a layout-change
   listener. Only when the orientation class genuinely changes between portrait and landscape
   (`(oldWidth > oldHeight) != (newWidth > newHeight)`) and a profile has already been loaded, the
   listener calls `reloadKeymap(snapshotCurrentKeymap(oldWidth, oldHeight))` using an in-memory
   `KeymapProfile` snapshot—without calling `saveKeymap()`. The display-only `ShowKeymapService`
   uses this method before showing its overlay, so the view is not attached on every call path.

## Possible orientation-reload and animation timing issue

`loadKeymap()` builds editor components from the profile data. Components animate their views to
their stored positions during construction; for example, regular keys animate for one second.
Both `snapshotCurrentKeymap()` and `saveKeymap()` read positions from the live views.

If an orientation-class change occurs after components have been created but before those animations
finish, `snapshotCurrentKeymap()` can capture intermediate live view positions (potentially near
`(0,0)`) and pass that in-memory snapshot into `reloadKeymap()` (which is only persisted if
`closeEditor()` / `saveKeymap()` subsequently runs). This is a hypothesis to verify, not a confirmed
root cause on a particular device or launch path.

When investigating a reproduction, compare orientation-class layout changes,
`snapshotCurrentKeymap()` / `reloadKeymap()` invocations, component animation completion, and the
coordinates captured before any later `closeEditor()` / `saveKeymap()` persistence.
