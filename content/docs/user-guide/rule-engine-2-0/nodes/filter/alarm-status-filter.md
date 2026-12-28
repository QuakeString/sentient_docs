+++
title = "Alarm status filter"
description = "Filter messages based on alarm status."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **alarm status filter** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Filter messages based on alarm status.

Checks if alarm status matches configured statuses (ACTIVE_UNACK, ACTIVE_ACK, CLEARED_UNACK, CLEARED_ACK).

## Outputs

The node sends the message on through one of these outputs:

- **True**
- **False**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Alarm status** | `["ACTIVE_UNACK"]` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "alarmStatusList": [
    "ACTIVE_UNACK"
  ]
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
