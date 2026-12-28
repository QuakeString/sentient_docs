+++
title = "API keys"
description = "Give a program or an AI assistant access to SENTIENT IIoT with a key in place of a password."
aliases = ["docs/user-guide/ui/api-keys"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
An **API key** lets a program work with SENTIENT IIoT as you, without your password: a script that reads values, another system that creates devices, an AI assistant over the [MCP server](/docs/ai/mcp/). You can give it an end date and take it back at any time.

## Make a key

1. Open your profile and **API keys**, or as an administrator the tab **API keys** of a user.
2. Click **Generate API key**.
3. Enter a **Description** that says what the key is for, and choose the **Expiration time**: **Never** or a date.
4. Click **Generate**. The key is shown once. Copy it and keep it safe; it cannot be shown again.

The window also shows a command to test the key. It should return your user.

## Use it

Send the key in the header of every call:

```bash
curl -H "X-Authorization: ApiKey <key>" http://localhost:8080/api/auth/user
```

The key has the rights of the user it belongs to, no more. For a program, make a user of its own with a [role](/docs/administration/roles/) that allows only what the program needs, and make the key for that user.

## Manage keys

The list shows each key with its **Status** (**Active**, **Inactive**, **Expired**), its end date and when it was **Last used**.

| To | Do |
|---|---|
| Stop a key for a while | **Disable** it, and enable it again later |
| Stop a key for good | Delete it |
| Replace a key | Make a new one, change the program, delete the old one |

## Good to know

- Over plain HTTP the key travels unencrypted. Use HTTPS outside a closed network.
- A key that was never used, or not for a long time, is a candidate for deleting.
- What a key does is in the [audit log](/docs/user-guide/audit-log/) under its user.
