---
title: Disable logging
description: Disable colored logcat output in the terminal.
---
To disable colored logcat output in the terminal, add `--xtmapper-args --no-logcat` to the end of the `cage_xtmapper.sh` command. The script passes all arguments after `--xtmapper-args` to the [XtMapper `app_process`](../../guides/activation/#activation-using-command).
```bash
cage_xtmapper.sh ... --xtmapper-args --no-logcat
```
