+++
title = "Push to cloud"
description = "Push message to cloud."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **push to cloud** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Push message to cloud.

Pushes message from Edge to the cloud server.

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
  "scope": "SERVER_SCOPE"
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
