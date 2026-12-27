+++
title = "Originator attributes"
description = "Adds attributes and/or latest time series data for the message originator to the message or message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **originator attributes** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds attributes and/or latest time series data for the message originator to the message or message metadata.

Useful when you need to retrieve some attributes or the latest telemetry readings from the message originator that are not included in the incoming message to use them for further message processing. For example to filter messages based on the threshold value stored in the attributes.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Attributes and latest telemetry to fetch** |  |  |
| **Add the values to** | `METADATA` |  |
| **Tell failure if any of the attributes are missing** | on | If at least one selected key doesn't exist the outbound message will report "Failure". |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "clientAttributeNames": [],
  "sharedAttributeNames": [],
  "serverAttributeNames": [],
  "latestTsKeyNames": [],
  "tellFailureIfAbsent": true,
  "getLatestValueWithTs": false,
  "fetchTo": "METADATA"
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
