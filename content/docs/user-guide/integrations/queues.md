+++
title = "Queues and streams"
description = "Read from Kafka, Azure Event Hub, Azure IoT Hub, Azure Service Bus, AWS SQS, AWS Kinesis, Google Pub/Sub, Apache Pulsar or RabbitMQ."
aliases = ["/docs/user-guide/integrations/aws-kinesis/", "/docs/user-guide/integrations/azure-event-hub/", "/docs/user-guide/integrations/azure-iot-hub/", "/docs/user-guide/integrations/azure-service-bus/", "/docs/user-guide/integrations/kafka/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
These integrations connect out to a message system and read from it. Every message goes to the [uplink data converter](/docs/user-guide/integrations/decode/).

Add one with **Integration center > Integrations > Add integration**, choose the type, and fill in **Connection**. **Check connection** tests the settings.

## Kafka

| Setting | Meaning |
|---|---|
| **Bootstrap servers** | Addresses of the brokers, `host:port`, separated by commas |
| **Topics** | Topics to read |
| **Group ID** | Consumer group. Two integrations with the same group share the messages |
| **Auto offset reset** | Where to start when the group has no position yet: the earliest or the latest message |
| **Additional properties** | Further client properties, for example for SASL and TLS |

## Azure Event Hub and Azure IoT Hub

Both are read through their Kafka-compatible endpoint, so the settings are those of Kafka. For Event Hub, the bootstrap server is `<namespace>.servicebus.windows.net:9093` and the topic is the event hub's name. For IoT Hub, use its Event Hub-compatible endpoint and name. Put the sign-in in **Additional properties**: `security.protocol` `SASL_SSL`, `sasl.mechanism` `PLAIN`, `sasl.username` `$ConnectionString` and the connection string as `sasl.password`.

## Azure Service Bus

| Setting | Meaning |
|---|---|
| **Connection string** | From the shared access policy of the namespace |
| **Queue** | Queue to read |

## AWS SQS

| Setting | Meaning |
|---|---|
| **Queue URL** | Address of the queue |
| **Region** | AWS region |
| **Access key ID**, **Secret access key** | A key that may read the queue |

## AWS Kinesis

| Setting | Meaning |
|---|---|
| **Stream name** | Stream to read |
| **Region** | AWS region |
| **Iterator type** | Where to start reading |
| **Access key ID**, **Secret access key** | A key that may read the stream |

## Google Pub/Sub

| Setting | Meaning |
|---|---|
| **Project ID** | Google Cloud project |
| **Subscription** | Subscription to read |
| **Service account JSON** | Optional. Empty uses the default credentials of the machine |

## Apache Pulsar

| Setting | Meaning |
|---|---|
| **Service URL** | Address of the Pulsar service |
| **Topic** | Topic to read |
| **Subscription** | Subscription name |

## RabbitMQ

| Setting | Meaning |
|---|---|
| **Connection URI** | `amqp://user:password@host:5672/vhost` |
| **Queue** | Queue to read |
| **Consumer tag** | Name of this consumer |

RabbitMQ integrations are not available when the server is installed natively on Windows.

## To send to these systems

An integration of these types reads. To write to Kafka, RabbitMQ, AWS or Azure from a rule chain, use the [external rule nodes](/docs/user-guide/rule-engine-2-0/nodes/external/).
