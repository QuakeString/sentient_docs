+++
title = "Entity details"
description = "Add entity details to message."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **entity details** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Add entity details to message.

Fetches entity name, type, and label.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "addToMetadata": true,
  "detailsFields": [
    "name",
    "type",
    "label"
  ]
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
