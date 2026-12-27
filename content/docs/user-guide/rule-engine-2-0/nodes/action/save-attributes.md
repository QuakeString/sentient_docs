+++
title = "Save attributes"
description = "Saves attribute data with a configurable scope and according to configured processing strategies."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **save attributes** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Saves attribute data with a configurable scope and according to configured processing strategies.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Processing settings: Basic or Advanced** |  | Define how incoming messages are processed. Basic processing settings allow you to select preconfigured strategies, while Advanced settings allow you to select individual processing strategies for each action. |
| **Strategy** |  |  |
| **Deduplication interval** |  |  |
| **Advanced settings** |  |  |
| **Attributes scope** | `SERVER_SCOPE` | Use the 'scope' metadata key to dynamically set the attribute scope per message. If provided, this overrides the scope set in the configuration. |
| **Save attributes only if the value changes** |  | Updates the attributes on every incoming message disregarding if their value has changed. Increases API usage and reduces performance. |
| **Send attributes updated notification** |  | Send notification about updated attributes as a separate message to the rule engine queue. |
| **Force notification to the device** |  | If enabled, force notification to the device about shared attributes update. If disabled, the notification behavior is controlled by the 'notifyDevice' parameter from the incoming message metadata. To turn off the notification, the message metadata must contain the 'notifyDevice' parameter set to 'false'. Any other case will trigger the notification to the device. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "scope": "SERVER_SCOPE"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
