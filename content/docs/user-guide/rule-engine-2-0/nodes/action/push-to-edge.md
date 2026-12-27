+++
title = "Push to edge"
description = "Push message to Edge."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **push to edge** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Push message to Edge.

Pushes messages to Edge instances for edge computing synchronization.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Attributes scope** | `SERVER_SCOPE` | Use the 'scope' metadata key to dynamically set the attribute scope per message. If provided, this overrides the scope set in the configuration. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "edgeNamePattern": ".*",
  "scope": "SERVER_SCOPE"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
