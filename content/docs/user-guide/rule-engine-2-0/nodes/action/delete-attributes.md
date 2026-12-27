+++
title = "Delete attributes"
description = "Delete entity attributes."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **delete attributes** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Delete entity attributes.

Deletes specified attributes from the originator entity.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Attributes scope** | `SERVER_SCOPE` | Use the 'scope' metadata key to dynamically set the attribute scope per message. If provided, this overrides the scope set in the configuration. |
| **Attributes keys** | empty | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Send attributes deleted notification** |  | Send notification about deleted attributes as a separate message to the rule engine queue. |
| **Force notification to the device** |  | If enabled, force notification to the device about shared attributes removal. If disabled, the notification behavior is controlled by the 'notifyDevice' parameter from the incoming message metadata. To turn on the notification, the message metadata must contain the 'notifyDevice' parameter set to 'true'. In any other case, the notification will not be triggered to the device. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "scope": "SERVER_SCOPE",
  "keys": []
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
