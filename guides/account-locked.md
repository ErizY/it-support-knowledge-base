# The account is locked

**Use this when:** someone can't sign in and sees a message that the account is locked.

## Check first

- **Confirm who they are** using your company's process. Don't rely on a name, an email or a caller ID.
- Is it locked, or is the password wrong or expired? The messages look similar but the fixes differ.
- Did they change their password recently?

## Fix it

**On a company domain**, in PowerShell with the Active Directory tools:

```powershell
Get-ADUser jo.example -Properties LockedOut, PasswordExpired, Enabled |
    Select-Object LockedOut, PasswordExpired, Enabled
Unlock-ADAccount jo.example
```

If `Enabled` is `False`, stop. Someone disabled the account on purpose, so find out why before changing it.

**If it locks again**, something is still using the old password. Check these:

1. Email on a phone or tablet
2. Saved passwords in **Credential Manager**
3. Mapped drives, and other PCs where they are still signed in
4. Scheduled tasks or services running under their account

## Escalate if

- The account keeps locking and you can't find the cause. An administrator can look up event 4740 on the domain controller, which names the PC responsible.
- Several accounts lock at the same time. Report it to security straight away, as it may be an attack.
- You can't confirm who is asking.

## Why this works

Unlocking only resets the counter. If a device keeps trying an old password, the account will lock again.

[All guides](../README.md)
