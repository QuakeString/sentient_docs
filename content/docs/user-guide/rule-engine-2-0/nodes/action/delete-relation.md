+++
title = "Delete relation"
description = "Delete entity relation."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **delete relation** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Delete entity relation.

Deletes a relation between entities.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Direction** | `FROM` |  |
| **Relation type** | `Contains` |  |
| **Delete relation with specific entity** | off | If enabled, will delete the relation with just one specific entity. Otherwise, the relation will be removed with all matching entities. |
| **Entity type** | empty |  |
| **Name pattern** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "deleteForSingleEntity": false,
  "direction": "FROM",
  "entityType": null,
  "entityNamePattern": "",
  "relationType": "Contains"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
