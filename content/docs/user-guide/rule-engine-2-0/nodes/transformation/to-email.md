+++
title = "To email"
description = "Transforms message to email message."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **to email** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Transforms message to email message.

Transforms message to email message. If transformation completed successfully output message type will be set to SEND_EMAIL . Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **From** | `info@testmail.org` | Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |
| **To** | `${userEmail}` |  |
| **Cc** |  |  |
| **Bcc** |  |  |
| **Subject** | `Device ${deviceType} temperature high` |  |
| **Mail body type** | `false` |  |
| **Body type template** |  | After template evaluation value should be true for HTML, and false for Plain text. |
| **Body** | `Device ${deviceName} has high temperature $[temperature]` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "fromTemplate": "info@testmail.org",
  "toTemplate": "${userEmail}",
  "subjectTemplate": "Device ${deviceType} temperature high",
  "bodyTemplate": "Device ${deviceName} has high temperature $[temperature]",
  "mailBodyType": "false"
}
```

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
