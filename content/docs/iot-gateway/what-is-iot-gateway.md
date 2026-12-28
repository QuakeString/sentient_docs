+++
title = "What is SENTIENT Gateway?"
description = "What SENTIENT Gateway does, where it runs and how it keeps data when the network fails."
aliases = ["/docs/iot-gateway/features/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
Machines do not speak the language of a server. A PLC speaks S7 or EtherNet/IP, a meter speaks Modbus, a building controller speaks BACnet. **SENTIENT Gateway** stands between them and SENTIENT IIoT.

## What it does

- **Reads** values from machines over their own protocol, at the interval you set.
- **Sends** them to SENTIENT IIoT, where each machine is a device with telemetry and attributes.
- **Writes** set points and commands from a dashboard or a rule back to the machine.
- **Keeps** the values when the connection to the server fails, and sends them when it is back. The values keep their original time.
- **Reports** its own state: version, connectors, errors, statistics.

## Where it runs

On a small computer in the same network as the machines: an industrial PC, a panel PC, or the server itself. It runs in Docker, or as a program on [Windows](/docs/iot-gateway/install-windows/) or [Linux](/docs/iot-gateway/install-linux/).

The gateway opens the connection to SENTIENT IIoT, not the other way round. So it works behind a router or a firewall, without an open port at the site.

## How you work with it

Everything is set up in SENTIENT IIoT, on the page of the gateway:

| Part | Use |
|---|---|
| **Connectors configuration** | Add a connector per protocol, with its devices and keys |
| **General configuration** | Storage, logs, statistics, remote shell |
| Logs | The messages of the gateway and of each connector |
| Statistics | Messages sent, values stored, memory and processor use |
| **Launch command** | The file and the command that start this gateway |

The gateway takes over a change a few seconds after you save it. It also keeps a copy of its configuration, so it starts and reads the machines when the server cannot be reached.

## One gateway or several

One gateway can run many connectors and many devices. Use more than one gateway when machines are in separate networks, or in different buildings.

## Related

- [Getting started](/docs/iot-gateway/getting-started/)
- [All connectors](/docs/iot-gateway/#connectors)
