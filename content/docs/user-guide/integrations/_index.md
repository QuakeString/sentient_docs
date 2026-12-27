+++
title = "Integrations"
description = "Take in data from other platforms, brokers and network servers: an integration receives it and a data converter turns it into devices, telemetry and attributes."
aliases = ["/docs/user-guide/integrations/custom/", "/docs/user-guide/integrations/ibm-watson-iot/", "/docs/user-guide/integrations/kpn-things/", "/docs/user-guide/integrations/ocean-connect/", "/docs/user-guide/integrations/opc-ua/", "/docs/user-guide/integrations/particle/", "/docs/user-guide/integrations/remote-integrations/", "/docs/user-guide/integrations/tuya/"]

[extra]
status = "checked"
checked = "4.4.3.30"
hide_children = true
+++
{{ video(n="5.6") }}

An integration brings data into SENTIENT IIoT from a system that does not speak the device API: a LoRaWAN network server, an MQTT broker of another vendor, a message queue, a cloud service that pushes over HTTP, or devices that send raw TCP or UDP frames.

Each integration has an **uplink data converter**, a short script that turns the incoming message into a device name, telemetry and attributes. From there the data takes the normal path: the device is found or created, and the message goes through the rule engine like any other.

## How data flows

1. The integration receives a message: it listens on an address, or it connects out and subscribes.
2. The [uplink data converter](/docs/user-guide/integrations/decode/) decodes it.
3. SENTIENT IIoT finds the device or asset by name. If it does not exist and **Allow creating devices/assets** is on, it is created.
4. Telemetry and attributes go to the rule engine and are saved by the device's rule chain.

For the other direction, a rule chain sends a message through the **integration downlink** node. A downlink data converter encodes it and the integration publishes it. Downlink works for MQTT-based integrations.

## Integration types

Open **Integration center > Integrations** and click **Add integration** to see them all.

| Group | Types | How data arrives | Page |
|---|---|---|---|
| HTTP | HTTP | The other system sends a POST to an address of this integration | [HTTP](/docs/user-guide/integrations/http/) |
| MQTT | MQTT, AWS IoT | SENTIENT IIoT connects to the broker and subscribes | [MQTT](/docs/user-guide/integrations/mqtt/) |
| LoRaWAN and LPWAN | ChirpStack, The Things Stack, The Things Industries, LORIOT, ThingPark, ThingPark Enterprise, Sigfox | Over MQTT or as a webhook, depending on the network server | [LoRaWAN network servers](/docs/user-guide/integrations/lorawan/) |
| Queues and streams | Kafka, Azure Event Hub, Azure IoT Hub, Azure Service Bus, AWS SQS, AWS Kinesis, Google Pub/Sub, Apache Pulsar, RabbitMQ | SENTIENT IIoT connects and reads | [Queues and streams](/docs/user-guide/integrations/queues/) |
| Raw sockets | UDP, TCP, CoAP | SENTIENT IIoT listens on a port | [UDP, TCP and CoAP](/docs/user-guide/integrations/sockets/) |
| Other services that push over HTTP | OceanConnect, Particle, T-Mobile IoT CDP, Tuya, KPN, Custom | A POST to the address of the integration, as for HTTP | [HTTP](/docs/user-guide/integrations/http/) |

To read PLCs, OPC UA servers, Modbus meters and other plant equipment, use the [SENTIENT Gateway](/docs/iot-gateway/) instead. It is made for that.

## Add an integration

1. Open **Integration center > Integrations** and click **Add integration**.
2. **Basic settings**: choose the type, enter a name. **Enabled** starts it after saving. **Allow creating devices/assets** lets it create devices it has not seen. The debug button records messages for a limited time.
3. **Uplink data converter**: **Create new** and write the decoder, or **Select existing**.
4. **Downlink data converter**: optional.
5. **Connection**: the settings of the type. For types that connect out, **Check connection** tests them before you save.

![The Add integration dialog with its four steps](/images/st/integration-add-type.webp)

The list shows each integration with its **Status** (**Active**, **Pending** or **Inactive**) and its **Daily activity**.

![The list of integrations](/images/st/integrations-list.webp)

## See what happens

Switch on **Debug mode** in the integration, then open it and click **See debug events** or its **Events** tab. Each event shows the message that came in, what the converter made of it, or the error. Debug mode switches itself off after a while, so it cannot fill the database.

The same exists on a data converter: its **Events** tab shows input and output of the script.

## Run an integration on an edge

Switch on **Edge template** to make an integration that runs on [SENTIENT Edge](/docs/edge/) instead of on the server. Assign it on **Edge management > Instances** with **Manage integrations**. See [Manage edges on the server](/docs/edge/config/management/#edge-template-integrations).

## Limits

The number of integrations is part of the licence. RabbitMQ integrations are not available when the server is installed natively on Windows; they work in Docker and on Linux.
