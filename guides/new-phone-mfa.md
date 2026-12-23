# New phone, and MFA no longer works

**Use this when:** someone has replaced or lost their phone and can't approve sign-ins.

## Check first

- **Confirm who they are first.** Attackers often pretend to have a new phone. Use a video call, their manager or your company's process.
- Do they still have the old phone? If so, they can add the new one themselves.
- Was the phone lost or stolen? If so, follow [A lost or stolen device](lost-device.md) as well.

## Fix it

**If they still have the old phone:**

1. On a PC, go to [mysignins.microsoft.com/security-info](https://mysignins.microsoft.com/security-info) and sign in using the old phone.
2. Choose **Add sign-in method** and set up the authenticator app on the new phone.
3. Test it, then remove the old phone from the list.

**If the old phone is gone**, an administrator can do this in the [Entra admin centre](https://entra.microsoft.com):

1. Open the user, then **Authentication methods**.
2. Remove the old phone.
3. Create a **Temporary Access Pass**, if your company uses them, and give it to the user by a trusted route.
4. The user signs in with the pass and sets up the new phone.

## Escalate if

- You can't confirm who they are.
- They have had sign-in requests they didn't make. Treat the account as compromised.
- The person is an administrator.

## Why this works

The authenticator app is registered to one phone. Restoring a backup may bring back the account name, but work accounts usually need setting up again.

[All guides](../README.md)
