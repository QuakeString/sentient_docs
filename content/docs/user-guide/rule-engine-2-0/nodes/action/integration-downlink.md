+++
title = "Integration downlink"
description = "Sends the message out through an integration downlink."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **integration downlink** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Sends the message out through an integration downlink.

Runs the target integration's downlink data converter (encoder) to produce the payload and publishes it through the integration's client (MQTT). The integration may be selected in the node config or supplied per-message via metadata integrationId . Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Name** | empty |  |
| **0 - At most once** | `1` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "integrationId": "",
  "qos": 1
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
