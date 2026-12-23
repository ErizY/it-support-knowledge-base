# The PC is slow

**Use this when:** a PC takes a long time to start, open programs or respond.

## Check first

- When did it start, and did anything change that day?
- Is everything slow, or only one program or website?
- When was it last restarted? Check **Task Manager > Performance > CPU > Up time**.

## Fix it

1. Save any open work and choose **Restart**, not Shut down.
2. Open Task Manager with `Ctrl + Shift + Esc`. Sort the Processes tab by CPU, Memory and Disk in turn.
3. If one program is far above the rest, close it. If it comes back, update or reinstall it.
4. In **Startup apps**, disable anything the user doesn't need at sign-in. Leave security software on.
5. Check free space. Below about 15%, follow [The disk is full](disk-full.md).
6. Run a quick scan in Windows Security.

## Escalate if

- Memory stays above 90% in normal use. The PC may need more.
- Disk use stays at 100% when nothing is running, or the drive makes a noise. **Back up the user's files first**, because the drive may be failing.
- The scan finds malware.

## Why this works

With Fast Startup on, Shut down saves part of Windows and loads it again next time. Restart loads everything fresh.

[All guides](../README.md)
