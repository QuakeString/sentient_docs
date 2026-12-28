+++
title = "Microsoft Teams"
description = "Send Microsoft Teams notification."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **microsoft teams** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Send Microsoft Teams notification.

Sends notification to Microsoft Teams channel using webhook.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Teams webhook URL** | empty | The channel's Workflows webhook URL, or an older Incoming Webhook URL. |
| **Title** | empty |  |
| **Message template** | `Device ${deviceName} sent $[*]` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Button text** | empty |  |
| **Button link** | empty |  |
| **Automatic (from the webhook URL)** |  |  |
| **Accent colour** | empty | Hex colour, MessageCard only. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "webhookUrl": "",
  "title": "",
  "messageTemplate": "Device ${deviceName} sent $[*]",
  "themeColor": "",
  "useOldApi": null,
  "buttonText": "",
  "buttonUrl": ""
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
