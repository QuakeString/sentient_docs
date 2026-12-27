+++
title = "Tenant attributes"
description = "Adds message originator tenant attributes or latest telemetry into message or message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **tenant attributes** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds message originator tenant attributes or latest telemetry into message or message metadata.

Useful when you need to retrieve some common configuration or threshold set that is stored as tenant attributes or telemetry data and use it for further message processing. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Data to fetch** | `ATTRIBUTES` |  |
| **Latest telemetry mapping** |  | All input fields support templatization. Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |
| **Add the values to** | `METADATA` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "dataMapping": {
    "alarmThreshold": "threshold"
  },
  "dataToFetch": "ATTRIBUTES",
  "fetchTo": "METADATA"
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
