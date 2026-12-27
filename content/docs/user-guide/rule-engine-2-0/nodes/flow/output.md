+++
title = "Output"
description = "Mark rule chain output point."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **output** node is a flow node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Mark rule chain output point.

Marks the output point of a rule chain when used as a nested chain.

## Outputs

This node has no outputs: the message ends here.

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "version": 0
}
```

Related: [Flow nodes](/docs/user-guide/rule-engine-2-0/nodes/flow/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
