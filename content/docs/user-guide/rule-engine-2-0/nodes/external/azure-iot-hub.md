+++
title = "Azure IoT Hub"
description = "Send to Azure IoT Hub."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **azure iot hub** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Send to Azure IoT Hub.

Sends device-to-cloud messages to Azure IoT Hub.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Topic** | `devices/<device_id>/messages/events/` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Hostname** | `<iot-hub-name>.azure-devices.net` |  |
| **Device ID** | `<device_id>` |  |
| **Protocol version** | `MQTT_3_1_1` |  |
| **Credentials type** | `sas` |  |
| **SAS Key** | empty |  |
| **CA certificate file** | empty |  |
| **Client certificate file** | empty |  |
| **Client private key file** | empty |  |
| **Private key password** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "topicPattern": "devices/<device_id>/messages/events/",
  "host": "<iot-hub-name>.azure-devices.net",
  "port": 8883,
  "connectTimeoutSec": 10,
  "clientId": "<device_id>",
  "cleanSession": true,
  "ssl": true,
  "protocolVersion": "MQTT_3_1_1",
  "credentials": {
    "type": "sas",
    "sasKey": "",
    "caCert": null,
    "caCertFileName": null,
    "privateKey": null,
    "privateKeyFileName": null,
    "cert": null,
    "certFileName": null,
    "password": null
  }
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
