+++
title = "Kafka"
description = "Publish to Kafka."
aliases = ["/docs/reference/actions/kafka-plugin-action/", "/docs/reference/plugins/kafka/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **kafka** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Publish to Kafka.

Publishes message to Kafka topic.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Topic pattern** | `my-topic` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Key pattern** |  | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Bootstrap servers** | `localhost:9092` |  |
| **Automatically retry times if fails** | `0` |  |
| **Produces batch size in bytes** | `16384` |  |
| **Time to buffer locally (ms)** | `0` |  |
| **Client buffer max size in bytes** | `33554432` |  |
| **Number of acknowledgments** | `all` |  |
| **Key** |  |  |
| **Add message metadata key-value pairs to Kafka record headers** | off |  |
| **Charset encoding** |  |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "topicPattern": "my-topic",
  "bootstrapServers": "localhost:9092",
  "retries": 0,
  "batchSize": 16384,
  "linger": 0,
  "bufferMemory": 33554432,
  "acks": "all",
  "keySerializer": "org.apache.kafka.common.serialization.StringSerializer",
  "valueSerializer": "org.apache.kafka.common.serialization.StringSerializer",
  "otherProperties": {},
  "addMetadataKeyValuesAsKafkaHeaders": false
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
