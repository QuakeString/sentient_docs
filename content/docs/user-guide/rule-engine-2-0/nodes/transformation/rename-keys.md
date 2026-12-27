+++
title = "Rename keys"
description = "Renames message or message metadata keys."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rename keys** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Renames message or message metadata keys.

Renames keys in the message or message metadata according to the provided mapping. If key to rename doesn't exist in the specified source (message or message metadata) it will be ignored. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Rename keys in** | `DATA` |  |
| **keys mapping** |  |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "renameKeysMapping": {
    "temperatureCelsius": "temperature"
  },
  "renameIn": "DATA"
}
```

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
