# The printer shows as offline

**Use this when:** documents sit in the queue, or Windows says the printer is offline.

## Check first

- Is the printer on, with paper and no error on its screen?
- Can anyone else print to it? If not, the fault is the printer or the network.
- Is the PC on the right network? Printers often can't be reached from guest Wi-Fi.

## Fix it

1. Turn the printer off, wait 30 seconds and turn it on again.
2. In the print queue, open the Printer menu and clear **Use Printer Offline**.
3. Cancel stuck jobs. If one won't clear, the commands below **delete every job waiting on that PC**, so tell the user first. Run them in PowerShell as administrator:

   ```powershell
   Stop-Service Spooler
   Remove-Item "$env:SystemRoot\System32\spool\PRINTERS\*" -Force
   Start-Service Spooler
   ```
4. Compare the IP address on the printer's own menu with **Printer properties > Ports**. If they differ, the printer's address has changed. Remove the printer and add it again.
5. Print a test page.

## Escalate if

- Nobody can print, or the fault is on a shared print server.
- The printer's address keeps changing. It needs a reserved address.
- The printer shows a hardware error.

## Why this works

Windows remembers a printer by its address. If the router gives the printer a new one, Windows keeps sending jobs to the old one.

[All guides](../README.md)
