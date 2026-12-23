# Windows Update is stuck or failing

**Use this when:** an update stays at the same percentage, or fails with an error code.

## Check first

- How long has it been? A large update can take over an hour, so leave it at least two before you step in.
- Is there enough free space? Allow at least 20 GB for a yearly feature update.
- Is it a work PC? Your company may be holding updates back on purpose.

## Fix it

1. Restart and try again.
2. Run **Settings > System > Troubleshoot > Other troubleshooters > Windows Update**.
3. Write down the error code from **Update history** and look it up on Microsoft's website.
4. Repair Windows' own files. In a terminal as administrator, run these in order:

   ```powershell
   DISM /Online /Cleanup-Image /RestoreHealth
   sfc /scannow
   ```

5. Clear the update download folder, then check for updates again:

   ```powershell
   Stop-Service wuauserv, bits
   Rename-Item C:\Windows\SoftwareDistribution SoftwareDistribution.old
   Start-Service bits, wuauserv
   ```

   Update history will look empty afterwards. The updates are still installed. Delete the `.old` folder once updates work.

## Escalate if

- The same update fails on several PCs.
- The PC won't start after an update. **Find the BitLocker recovery key before trying a repair.**
- `sfc` reports files it couldn't repair.

## Why this works

`DISM` repairs the store of good copies, and `sfc` uses that store to replace damaged files. That is why DISM goes first.

[All guides](../README.md)
