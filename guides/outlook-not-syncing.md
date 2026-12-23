# Outlook isn't sending or receiving

**Use this when:** new email doesn't arrive, or messages stay in the Outbox.

## Check first

- Does it work at [outlook.office.com](https://outlook.office.com)? **This is the most useful test.** If webmail works, the fault is on the PC. If it doesn't, it's the account or the service.
- Does the bottom of the Outlook window say **Working Offline** or **Disconnected**?
- Is it one missing message? Check Junk, Focused/Other and any rules.

## Fix it

**If webmail works (classic Outlook for Windows):**

1. On the **Send / Receive** tab, make sure **Work Offline** is off.
2. Look in the Outbox. A very large attachment can hold up everything behind it.
3. Close Outlook. Press `Windows + R` and run `outlook.exe /safe`. If that works, an add-in is the cause. Turn them off one at a time in **File > Options > Add-ins**.
4. Create a new profile in **Control Panel > Mail > Show Profiles**. Keep the old one until the new one works.

**If webmail doesn't work:**

1. Check whether the mailbox is full.
2. Ask an administrator to check the licence and **Service health** in the Microsoft 365 admin centre.

## Escalate if

- Webmail fails for more than one person.
- The user sees rules or sent messages they didn't create. Treat the account as compromised.
- They have local PST files. Don't delete the old profile until you know where those are.

## Why this works

Webmail uses the same mailbox but none of the software on the PC, so it splits the problem in half.

[All guides](../README.md)
