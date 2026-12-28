+++
title = "Getting started with SENTIENT Gateway"
description = "Add a gateway in SENTIENT IIoT, start it with Docker and see it turn active."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
{{ video(n="2.1") }}

At the end of this page your gateway is active and ready for its first connector. It takes about five minutes.

## What you need

- SENTIENT IIoT, signed in as tenant administrator.
- A computer for the gateway, in the network of your machines, with Docker. It can be the computer with SENTIENT IIoT. Without Docker, use the [installer for Windows](/docs/iot-gateway/install-windows/) or the [Linux packages](/docs/iot-gateway/install-linux/).

## 1. Add the gateway

1. Open **Devices and assets**, then **Gateways**, and click the plus.
2. Give the gateway a name, choose the default profile and click **Create**.

## 2. Get its file

SENTIENT IIoT now shows the **Launch command**.

1. Click **Download** to get the configuration file `docker-compose.yml`. It holds the address of SENTIENT IIoT and an access token for this gateway. Keep the file private.
2. Copy the command.

## 3. Start it

On the gateway computer, open a terminal in the folder with the file and run:

```bash
docker compose up -d
```

Docker downloads the gateway and starts it. From now on it starts together with the computer.

## 4. Check it

Back in SENTIENT IIoT, close the window. The status of the gateway is **Active**, and its version is shown.

Not active after a minute? The gateway computer must reach SENTIENT IIoT on the MQTT port, 1883 by default. Look at the messages with `docker compose logs`.

## 5. Add a connector

The gateway has no devices yet. They come with a connector, one per protocol. Click **Connectors configuration** and add one:

- [Read a Siemens S7 PLC](/docs/iot-gateway/config/s7/)
- [Read a meter with Modbus](/docs/iot-gateway/config/modbus/)
- [Connect an OPC UA server](/docs/iot-gateway/config/opc-ua/)
- [All connectors](/docs/iot-gateway/#connectors)
