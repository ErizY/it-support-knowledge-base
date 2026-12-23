# The disk is full

**Use this when:** Windows warns about low space, or updates and downloads fail.

## Check first

- Which drive is full, and by how much? Look in **File Explorer > This PC**.
- Are the user's files backed up? Check before removing anything.

## Fix it

1. Go to **Settings > System > Storage** to see what is using the space.
2. Open **Temporary files**. Read the list before removing anything. **Downloads may be included**, and people keep things there.
3. Empty the Recycle Bin, once the user agrees.
4. In OneDrive, right-click large folders and choose **Free up space**. Files stay online and download when opened.
5. Uninstall programs the user no longer needs.
6. Turn on **Storage Sense** to help stop it happening again.

Aim for at least 15% free.

**Don't** delete files by hand from `C:\Windows`, including `WinSxS` and `Installer`. It can stop Windows from updating or programs from being repaired.

## Escalate if

- The space fills up again within days. Something may be writing large logs.
- The user needs more storage than the PC has.
- Another person's profile is using the space. Ask before removing it.

[All guides](../README.md)
