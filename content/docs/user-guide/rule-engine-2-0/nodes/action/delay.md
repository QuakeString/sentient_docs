+++
title = "Delay (deprecated)"
description = "Delays incoming message (deprecated)."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **delay (deprecated)** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Delays incoming message (deprecated).

Delays messages for a configurable period. Please note, this node acknowledges the message from the current queue (message will be removed from queue). Deprecated because the acknowledged message still stays in memory (to be delayed) and this does not guarantee that message will be processed even if the "retry failures and timeouts" processing strategy will be chosen. Output connections: Success .

## Outputs

The node sends the message on through one of these outputs:

- **Success**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Use period in seconds pattern** | off |  |
| **Period in seconds** | `60` |  |
| **Period in seconds pattern** |  | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Max pending messages** | `1000` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "periodInSeconds": 60,
  "maxPendingMsgs": 1000,
  "useMetadataPeriodInSecondsPatterns": false
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
