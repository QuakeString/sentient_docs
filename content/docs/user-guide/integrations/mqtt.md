+++
title = "MQTT integration"
description = "Subscribe to topics of another MQTT broker and decode the messages; publish downlinks back to it."
aliases = ["/docs/user-guide/integrations/aws-iot/", "/docs/user-guide/integrations/send-data-external-mqtt-brokers/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The MQTT integration connects SENTIENT IIoT to a broker that you do not control, or whose topics and payloads are not in the SENTIENT IIoT device format. SENTIENT IIoT is a client of that broker: it subscribes and reads.

Devices that can send in the SENTIENT IIoT format connect directly instead. See the [MQTT device API](/docs/reference/mqtt-api/).

## Set it up

1. Open **Integration center > Integrations**, click **Add integration** and choose **MQTT**.
2. Create or select the [uplink data converter](/docs/user-guide/integrations/decode/). The decoder gets the topic of each message as `metadata.topic`.
3. Fill in **Connection** and click **Check connection**.

| Setting | Meaning |
|---|---|
| **Host**, **Port** | Address of the broker |
| **Topic filters** | What to subscribe to, each with its **QoS**. `+` stands for one topic level; `#` stands for all further levels and must be last |
| **Credentials type** | **Anonymous**, **Basic** (user name and password) or **PEM** (CA certificate, client certificate, client private key) |
| **Enable SSL** | Connect with TLS |
| **Client ID** | Optional. Leave it empty for a generated one. Most brokers refuse two connections with the same client ID |
| **Clean session**, **Protocol version**, **Connection timeout, sec**, **Max bytes in message** | Under **Advanced settings** |
| **Downlink topic pattern**, **Retained** | For downlinks |

## Example decoder

A broker carries messages like `plant/line1/pump7/state` with the payload `{"rpm": 1480, "temp": 61.2}`:

```js
let data = decodeToJson(payload);
let parts = metadata.topic.split("/");
#{
  deviceName: parts[1] + " " + parts[2],
  deviceType: "Pump",
  telemetry: #{ speed: data.rpm, temperature: data.temp }
}
```

## Downlink

To publish to the broker from a rule chain:

1. Add a **Downlink data converter** to the integration. Its encoder returns the payload and, in `metadata.topic`, the topic. See [Data converters](/docs/user-guide/integrations/decode/#downlink-the-encoder).
2. In the rule chain, send the message to an [integration downlink](/docs/user-guide/rule-engine-2-0/nodes/action/integration-downlink/) node and choose the integration there.

## AWS IoT

The type **AWS IoT** is an MQTT connection to AWS IoT Core: enter the endpoint of your account as host, port 8883, and the certificate files of the AWS IoT thing as PEM credentials.
