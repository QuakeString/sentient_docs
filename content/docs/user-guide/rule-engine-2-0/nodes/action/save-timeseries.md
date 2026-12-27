+++
title = "Save time series"
description = "Saves time series data with a configurable TTL and according to configured processing strategies."
aliases = ["/docs/reference/actions/telemetry-plugin-action/", "/docs/reference/plugins/telemetry/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **save time series** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Saves time series data with a configurable TTL and according to configured processing strategies.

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
| **Use server timestamp** | off | Use the server’s current timestamp for time series data that lacks an explicit timestamp. This helps maintain proper ordering when processing messages from multiple sources or when messages arrive out of sequence. |
| **Default TTL** | `0` | Rule node will fetch Time-to-Live (TTL) value from the message metadata. If no value is present, it defaults to the TTL specified in the configuration. If the value is set to 0, the TTL from the tenant profile configuration will be applied. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "defaultTTL": 0,
  "skipLatestPersistence": false,
  "useServerTs": false
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
