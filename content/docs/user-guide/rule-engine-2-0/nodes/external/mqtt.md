+++
title = "MQTT"
description = "Publish to MQTT broker."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **mqtt** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Publish to MQTT broker.

Publishes message to external MQTT broker.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Topic pattern** | `my-topic` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Host** | `localhost` |  |
| **Port** | `1883` |  |
| **Connection timeout (sec)** | `10` |  |
| **Client ID** | empty | Optional. Leave empty for auto-generated Client ID. Be careful when specifying the Client ID. Majority of the MQTT brokers will not allow multiple connections with the same Client ID. To connect to such brokers, your mqtt Client ID must be unique. When platform is running in a micro-services mode, the copy of rule node is launched in each micro-service. This will automatically lead to multiple mqtt clients with the same ID and may cause failures of the rule node. To avoid such failures enable "Add Service ID as suffix to Client ID" option below. |
| **Add Service ID as suffix to Client ID** |  |  |
| **Parse to plain text** |  | If selected, request body message payload will be transformed from JSON string to plain text, e.g. msg = "Hello,\t"world"" will be parsed to Hello, "world". |
| **Protocol version** |  |  |
| **Clean session** |  |  |
| **Retained** |  |  |
| **Enable SSL** | off |  |
| **Credentials** |  |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "topicPattern": "my-topic",
  "host": "localhost",
  "port": 1883,
  "connectTimeoutSec": 10,
  "clientId": null,
  "ssl": false,
  "credentials": {
    "type": "anonymous"
  }
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
