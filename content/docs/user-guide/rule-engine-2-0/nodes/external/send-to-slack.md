+++
title = "Send Slack"
description = "Send Slack notification."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **send slack** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Send Slack notification.

Sends notification to Slack channel.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Message template** | `Device ${deviceName} sent $[*]` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Use system slack settings** | on |  |
| **Slack API token** | empty |  |
| **Send to** | `PUBLIC_CHANNEL` |  |
| **Conversation** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "messageTemplate": "Device ${deviceName} sent $[*]",
  "useSystemSettings": true,
  "botToken": null,
  "conversationType": "PUBLIC_CHANNEL",
  "conversation": null
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
