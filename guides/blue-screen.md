# The PC crashed with a blue or black screen

**Use this when:** Windows stops with a message that the device ran into a problem.

## Check first

- Once, or repeatedly? A single crash may never come back.
- What changed just before: an update, a new device or a new program?
- Write down the **stop code**, such as `MEMORY_MANAGEMENT`, and any file name shown.

## Fix it

**If Windows starts:**

1. Back up important files now.
2. Unplug anything new and restart.
3. Open **Reliability Monitor** by searching for "reliability history". Look at what happened on the day it started.
4. Update drivers through Windows Update or the PC maker's website. Avoid "driver updater" programs.
5. If it began after a driver update, open Device Manager, find the device and choose **Properties > Driver > Roll Back Driver**.
6. Run **Windows Memory Diagnostic**.

**If Windows doesn't start:**

1. Turn the PC off during startup three times. Recovery options should then appear.
2. Have the BitLocker recovery key ready. Personal PCs often have it at [aka.ms/myrecoverykey](https://aka.ms/myrecoverykey), and work PCs through IT.
3. Go to **Troubleshoot > Advanced options**, and try **Uninstall Updates** or **System Restore**.

## Escalate if

- It crashes repeatedly with different stop codes, which often points to hardware.
- The memory test finds errors.
- Several PCs crash after the same update.

[All guides](../README.md)
