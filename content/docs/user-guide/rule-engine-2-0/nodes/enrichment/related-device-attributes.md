+++
title = "Related device attributes"
description = "Add originators related device attributes and/or latest telemetry values into message or message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **related device attributes** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Add originators related device attributes and/or latest telemetry values into message or message metadata.

Related device lookup based on the configured relation query. If multiple related devices are found, only first device is used for message enrichment, other entities are discarded. Useful when you need to retrieve attributes and/or latest telemetry values from device that has a relation to the message originator and use them for further message processing. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Device relations query** |  |  |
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
  "fetchTo": "METADATA",
  "deviceRelationsQuery": {
    "direction": "FROM",
    "maxLevel": 1,
    "relationType": "Contains",
    "deviceTypes": [
      "default"
    ]
  }
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
