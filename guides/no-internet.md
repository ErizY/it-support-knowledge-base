# Connected, but no internet

**Use this when:** a PC shows Wi-Fi or a cable as connected, but websites and apps won't load.

## Check first

- Is it one website, one PC or everyone? If it's everyone, check the router and the provider's status page first.
- Is a VPN connected? Disconnect it and try again.
- Does public or hotel Wi-Fi need a sign-in page? Open a browser and go to `http://neverssl.com`.

## Fix it

Run these in order. The first one that fails shows where the problem is.

| Command | If it fails |
|---|---|
| `ipconfig` | An address starting `169.254` means the router didn't give the PC an address. Reconnect, then restart the router |
| `ping` followed by the Default Gateway address | The PC can't reach the router. Move closer or try a cable |
| `Test-NetConnection 1.1.1.1 -Port 443` in PowerShell | The router can't reach the internet. Restart it, then contact the provider |
| `nslookup www.microsoft.com` | Only names are failing. This is DNS, so continue below |

**If it's DNS:**

1. Run `ipconfig /flushdns` and try again.
2. Check that the DNS servers in `ipconfig /all` are the ones you expect. On a work PC, they should be the company's.

**If nothing above helps:** go to **Settings > Network & internet > Advanced network settings > Network reset**. This removes saved Wi-Fi passwords and VPN connections, so note them down first.

## Escalate if

- More than one person on the same network is affected.
- The PC has a fixed address or DNS setting you didn't expect.
- The fault comes back within a day.

## Why this works

Each test goes one step further from the PC, so you find the broken link instead of guessing.

[All guides](../README.md)
