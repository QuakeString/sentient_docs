+++
title = "Deduplication"
description = "Deduplicate messages for a configurable period based on a specified deduplication strategy."
aliases = ["/docs/reference/processors/alarm-deduplication-processor/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **deduplication** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Deduplicate messages for a configurable period based on a specified deduplication strategy.

Deduplicates the messages of each originator over the deduplication interval. Strategy FIRST sends the first message of the interval, LAST the last one, and ALL one message of the chosen type whose body lists every message body under messages . Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Interval** | `60` | Deduplication interval in seconds. |
| **Strategy** | `FIRST` |  |
| **Output message type** | empty |  |
| **Max pending messages** | `100` | Maximum number of messages that are stored in memory for each unique deduplication id. |
| **Max retries** | `3` | Maximum number of retries to push the deduplicated messages into the queue. 10 seconds delay is used between retries. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "interval": 60,
  "strategy": "FIRST",
  "outMsgType": null,
  "maxPendingMsgs": 100,
  "maxRetries": 3
}
```

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
