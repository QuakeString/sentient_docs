+++
title = "Send notification"
description = "Send notification to users."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **send notification** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Send notification to users.

Sends notification via configured delivery methods.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Notification template** |  |  |
| **Recipients** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "notificationTemplateId": null,
  "targets": []
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
