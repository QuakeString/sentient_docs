+++
title = "Originator telemetry"
description = "Adds message originator telemetry for selected time range into message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **originator telemetry** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds message originator telemetry for selected time range into message metadata.

Useful when you need to get telemetry data set from the message originator for a specific time range instead of fetching just the latest telemetry or if you need to get the closest telemetry to the fetch interval start or end. Also, this node can be used for telemetry aggregation within configured fetch interval.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Time series keys** | empty | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Use dynamic interval** | off | If selected, the rule node will use dynamic interval start and end based on the message and metadata patterns. |
| **Interval start** | `2` |  |
| **Time unit** | `MINUTES` |  |
| **Interval end** | `1` |  |
| **Time unit** | `MINUTES` |  |
| **Interval start** | empty |  |
| **Interval end** | empty |  |
| **Fetch mode** | `FIRST` |  |
| **Data aggregation function** | `NONE` |  |
| **Order by timestamp** | `ASC` |  |
| **Limit** | `1000` | Min limit value is 2, max - 1000. If you want to fetch a single entry, select fetch mode 'First' or 'Last'. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "latestTsKeyNames": [],
  "fetchMode": "FIRST",
  "startIntervalTimeUnit": "MINUTES",
  "startInterval": 2,
  "endIntervalTimeUnit": "MINUTES",
  "endInterval": 1,
  "useMetadataIntervalPatterns": false,
  "startIntervalPattern": "",
  "endIntervalPattern": "",
  "orderBy": "ASC",
  "aggregation": "NONE",
  "limit": 1000
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
