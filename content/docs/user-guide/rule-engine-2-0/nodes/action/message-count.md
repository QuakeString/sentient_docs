+++
title = "Message count"
description = "Count incoming messages."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **message count** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Count incoming messages.

Count incoming messages for specified interval and produces POST_TELEMETRY_REQUEST msg with messages count. Output connections: Success .

## Outputs

The node sends the message on through one of these outputs:

- **Success**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Interval in seconds** | `1` |  |
| **Output time series key prefix** | `messageCount` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "telemetryPrefix": "messageCount",
  "interval": 1
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
