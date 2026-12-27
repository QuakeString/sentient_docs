+++
title = "Entity type switch"
description = "Route messages by originator entity type."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **entity type switch** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Route messages by originator entity type.

Routes messages based on originator entity type (Device, Asset, Customer, etc.).

## Outputs


You can also name your own outputs on this node: type a new name when you draw the link to the next node.

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "version": 0
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
