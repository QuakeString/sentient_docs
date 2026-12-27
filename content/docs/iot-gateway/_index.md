+++
title = "SENTIENT Gateway"
description = "SENTIENT Gateway reads PLCs, meters, drives and sensors over their own protocols and sends the values to SENTIENT IIoT."
aliases = ["/docs/iot-gateway/custom/", "/docs/iot-gateway/custom/methods-and-datatypes/", "/docs/iot-gateway/custom/serial-connector/", "/docs/iot-gateway/guides/how-to-use-remote-converter-update/", "/docs/iot-gateway/roadmap/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
{{ video(n="2.1") }}

**SENTIENT Gateway** is a small program that runs near your machines. It speaks their protocols, such as Siemens S7, Modbus and OPC UA, reads their values and sends them to SENTIENT IIoT. When the network fails, it keeps the values and sends them later.

You set it up completely from SENTIENT IIoT: connectors, devices and keys. Nothing is edited on the gateway computer.

## Start here

| | |
|---|---|
| [What is SENTIENT Gateway?](/docs/iot-gateway/what-is-iot-gateway/) | What it does and how it works |
| [Getting started](/docs/iot-gateway/getting-started/) | Add a gateway, start it and see it active |
| Install | [Windows](/docs/iot-gateway/install-windows/), [Linux and Docker](/docs/iot-gateway/install-linux/) |
| [General configuration](/docs/iot-gateway/configuration/) | Storage, logs, statistics and remote access |
| [Key sheets](/docs/iot-gateway/key-sheets/) | Enter hundreds of keys quickly |
| [Write values to devices](/docs/iot-gateway/rpc-write/) | Set points and commands from a dashboard |

## Connectors

A connector is one protocol. A gateway runs as many connectors as you need.

### PLCs and controllers

| Connector | For |
|---|---|
| [Siemens S7](/docs/iot-gateway/config/s7/) | S7-300, S7-400, S7-1200, S7-1500 |
| [Modbus](/docs/iot-gateway/config/modbus/) | Meters, drives, PLCs, remote I/O over TCP or RS-485 |
| [OPC UA](/docs/iot-gateway/config/opc-ua/) | Machines and control systems with an OPC UA server |
| [EtherNet/IP](/docs/iot-gateway/config/ethernet-ip/) | Allen-Bradley and other CIP controllers |
| [Beckhoff ADS](/docs/iot-gateway/config/ads/) | TwinCAT controllers |
| [FANUC FOCAS](/docs/iot-gateway/config/focas/) | FANUC CNC machines |
| [IO-Link master](/docs/iot-gateway/config/io-link/) | Smart sensors on an IO-Link master, without a PLC |
| [MC Protocol](/docs/iot-gateway/config/mcprotocol/) | Mitsubishi MELSEC |
| [FINS](/docs/iot-gateway/config/fins/) | Omron |
| [PROFINET](/docs/iot-gateway/config/profinet/) | PROFINET IO devices |
| [EtherCAT](/docs/iot-gateway/config/ethercat/) | EtherCAT devices |
| [CAN](/docs/iot-gateway/config/can/) | Vehicles and mobile machines |
| [Serial](/docs/iot-gateway/config/serial/) | Devices with their own serial protocol |

### Energy and buildings

| Connector | For |
|---|---|
| [BACnet](/docs/iot-gateway/config/bacnet/) | Building controllers |
| [KNX](/docs/iot-gateway/config/knx/) | KNX installations |
| [DNP3](/docs/iot-gateway/config/dnp3/) | Substations and utilities |
| [IEC 61850](/docs/iot-gateway/config/iec61850/) | Protection and control devices |
| [OCPP](/docs/iot-gateway/config/ocpp/) | Electric vehicle charge points |

### Networks, files and other systems

| Connector | For |
|---|---|
| [MQTT](/docs/iot-gateway/config/mqtt/) | A broker at the site |
| [SNMP](/docs/iot-gateway/config/snmp/) | Switches, UPS units, printers |
| [REST](/docs/iot-gateway/config/rest/) | Devices that send HTTP requests |
| [Request](/docs/iot-gateway/config/request/) | An HTTP API that must be asked |
| [Socket](/docs/iot-gateway/config/socket/) | Raw TCP or UDP data |
| [ODBC](/docs/iot-gateway/config/odbc/) | A SQL database |
| [FTP](/docs/iot-gateway/config/ftp/) | Files on an FTP server |
| [BLE](/docs/iot-gateway/config/ble/) | Bluetooth Low Energy sensors |
| [XMPP](/docs/iot-gateway/config/xmpp/) | Devices that report over XMPP |

## More

- [Report strategies](/docs/iot-gateway/features-overview/report-strategy/)
- [Service methods of the gateway](/docs/iot-gateway/guides/how-to-use-gateway-rpc-methods/)
- [Renamed and removed devices](/docs/iot-gateway/how-device-removing-renaming-works/)
- [Local web page](/docs/iot-gateway/admin-ui/)
