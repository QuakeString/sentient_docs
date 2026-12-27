+++
title = "Create relation"
description = "Create entity relation."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **create relation** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Create entity relation.

Creates a relation between the originator and another entity.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Direction** | `FROM` |  |
| **Relation type** | `Contains` |  |
| **Entity type** | `DEVICE` |  |
| **Name pattern** | empty |  |
| **Profile name** | empty |  |
| **Create new entity if it doesn't exist** | off | If enabled, a new entity with specified parameters will be created unless it already exists. Existing entities will be used as is for relation. |
| **Remove current relations** | off | Removes current relations from the originator of the incoming message based on direction and type. |
| **Change originator to related entity** | off | Used to process submitted message as a message from another entity. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "direction": "FROM",
  "entityType": "DEVICE",
  "entityNamePattern": "",
  "entityTypePattern": null,
  "relationType": "Contains",
  "createEntityIfNotExists": false,
  "removeCurrentRelations": false,
  "changeOriginatorToRelatedEntity": false
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
