+++
title = "Message type filter"
description = "Filter messages by message type."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **message type filter** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Filter messages by message type.

Routes messages based on message type (POST_TELEMETRY_REQUEST, etc.).

## Outputs

The node sends the message on through one of these outputs:

- **True**
- **False**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Select message types** | `["POST_TELEMETRY_REQUEST"]` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "messageTypes": [
    "POST_TELEMETRY_REQUEST"
  ]
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
