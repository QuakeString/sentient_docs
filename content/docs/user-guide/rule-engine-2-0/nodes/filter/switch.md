+++
title = "Switch"
description = "Route messages to different chains based on script."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **switch** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Route messages to different chains based on script.

Evaluates script that returns route name for message routing.

## Outputs


You can also name your own outputs on this node: type a new name when you draw the link to the next node.

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Script language** | `JS` |  |
| **JavaScript function** | `return ['chain1', 'chain2'];` |  |
| **Rhai function** | `["chain1", "chain2"]` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "jsScript": "return ['chain1', 'chain2'];",
  "rhaiScript": "[\"chain1\", \"chain2\"]",
  "scriptLang": "JS"
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
