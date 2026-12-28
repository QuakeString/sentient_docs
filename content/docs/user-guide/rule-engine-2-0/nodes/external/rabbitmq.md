+++
title = "RabbitMQ"
description = "Publish to RabbitMQ."
aliases = ["/docs/reference/actions/rabbitmq-plugin-action/", "/docs/reference/plugins/rabbitmq/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rabbitmq** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Publish to RabbitMQ.

Publishes message to RabbitMQ exchange.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Exchange name pattern** | empty |  |
| **Routing key pattern** | empty |  |
| **Message properties** | empty |  |
| **Host** | `localhost` |  |
| **Port** | `5672` |  |
| **Virtual host** | `/` |  |
| **Username** | `guest` |  |
| **Password** | `guest` |  |
| **Automatic recovery** | off |  |
| **Connection timeout (ms)** | `60000` |  |
| **Handshake timeout (ms)** | `10000` |  |
| **Key** |  |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "exchangeNamePattern": "",
  "routingKeyPattern": "",
  "messageProperties": null,
  "host": "localhost",
  "port": 5672,
  "virtualHost": "/",
  "username": "guest",
  "password": "guest",
  "automaticRecoveryEnabled": false,
  "connectionTimeout": 60000,
  "handshakeTimeout": 10000,
  "clientProperties": {}
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
