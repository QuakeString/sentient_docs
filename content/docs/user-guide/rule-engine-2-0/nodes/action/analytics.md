+++
title = "Analytics"
description = "Sends the message to an analytics pipeline."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **analytics** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Sends the message to an analytics pipeline.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Analytics Pipeline** | empty | Select the analytics pipeline to execute on incoming message data. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "pipelineId": ""
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
