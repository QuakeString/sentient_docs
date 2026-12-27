+++
title = "Device state"
description = "Track device connectivity state."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **device state** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Track device connectivity state.

Monitors device connectivity and updates state attributes.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Select device connectivity event** | `ACTIVITY_EVENT` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "event": "ACTIVITY_EVENT"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
