+++
title = "Log"
description = "Log message to system logs."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **log** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Log message to system logs.

Logs message data and metadata to the system log.

## Outputs

The node sends the message on through one of these outputs:

- **Success**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Script language** | `RHAI` |  |
| **JavaScript function** | see below |  |
| **Rhai function** | see below |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "scriptLang": "RHAI",
  "jsScript": "return '\\nIncoming message:\\n' + JSON.stringify(msg) + '\\nIncoming metadata:\\n' + JSON.stringify(metadata);",
  "rhaiScript": "\"\\nIncoming message:\\n\" + stringify(msg) + \"\\nIncoming metadata:\\n\" + stringify(metadata)"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
