+++
title = "Copy key-value pairs"
description = "Copy key-value pairs."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **copy key-value pairs** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Copy key-value pairs.

Copies specified keys from message data to metadata or vice versa.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Copy key-values from** |  |  |
| **Keys** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "keys": [],
  "from": "DATA",
  "to": "METADATA",
  "overwrite": true
}
```

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
