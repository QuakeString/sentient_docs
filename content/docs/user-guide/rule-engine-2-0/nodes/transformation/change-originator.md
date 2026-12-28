+++
title = "Change originator"
description = "Change message originator."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **change originator** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Change message originator.

Changes message originator to related entity, customer, or tenant.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **New originator** | `CUSTOMER` |  |
| **Entity type** |  |  |
| **Name pattern** |  |  |
| **Relations query** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "originatorSource": "CUSTOMER",
  "relationsQuery": null
}
```

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
