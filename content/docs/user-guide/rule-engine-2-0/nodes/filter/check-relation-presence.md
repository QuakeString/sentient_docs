+++
title = "Check relation presence"
description = "Filter messages based on entity relations."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **check relation presence** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Filter messages based on entity relations.

Checks if originator has specific relation to another entity.

## Outputs

The node sends the message on through one of these outputs:

- **True**
- **False**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **originator** | `FROM` |  |
| **Relation type** | `Contains` |  |
| **Check relation to specific entity** | on | If enabled, checks the presence of relation with a specific entity otherwise, checks the presence of relation with any entity. In both cases, relation lookup is based on configured direction and type. |
| **Entity type** | `DEVICE` |  |
| **Entity** |  |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "checkForSingleEntity": true,
  "direction": "FROM",
  "entityType": "DEVICE",
  "relationType": "Contains"
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
