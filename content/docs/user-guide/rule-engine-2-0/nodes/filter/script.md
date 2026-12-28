+++
title = "Script"
description = "Filter incoming messages using Rhai or JavaScript script."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **script** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Filter incoming messages using Rhai or JavaScript script.

Evaluates boolean function using incoming message. Script function should return boolean value.

## Outputs

The node sends the message on through one of these outputs:

- **True**
- **False**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Script language** | `JS` |  |
| **JavaScript function** | `return msg.temperature > 20;` |  |
| **Rhai function** | `msg.temperature > 20` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "jsScript": "return msg.temperature > 20;",
  "rhaiScript": "msg.temperature > 20",
  "scriptLang": "JS"
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
