+++
title = "SNMP devices"
description = "Let SENTIENT IIoT poll a device over SNMP without a gateway: OIDs mapped to telemetry and attributes in the device profile."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
SENTIENT IIoT can poll a network device over SNMP by itself, without a gateway, when the server reaches the device over the network: a switch, a router, a UPS. What to read is set in the device profile; where the device is, in the device.

For devices in a plant network that the server cannot reach, and for traps, use the [SNMP connector](/docs/iot-gateway/config/snmp/) of SENTIENT Gateway.

## 1. The device profile

Create a [device profile](/docs/user-guide/device-profiles/) and choose **SNMP** as transport type.

| Setting | Meaning |
|---|---|
| **Timeout, ms**, **Retries** | How long to wait for the device and how often to try again |
| **Communication configs** | What is done with the device. Click **Add communication config** |

Each communication config has a **Scope**, which says what it is for: reading telemetry, reading client attributes, writing shared attributes, or commands. For the reading ones, **Querying frequency, ms** says how often.

In each config, **Add mapping** adds a value:

| Setting | Meaning |
|---|---|
| **Data type** | Type of the value |
| **Data key** | Name of the time series or attribute in SENTIENT IIoT |
| **OID** | The object to read or write, for example `1.3.6.1.2.1.1.3.0` |

## 2. The device

Create a device with this profile. In its transport configuration:

| Setting | Meaning |
|---|---|
| **Host**, **Port** | Address of the device and its SNMP port, usually 161 |
| **Protocol version** | v1, v2c or v3 |
| **Community string** | For v1 and v2c |
| **User name**, **Security name**, **Authentication protocol**, **Authentication passphrase**, **Privacy protocol**, **Privacy passphrase**, **Context name**, **Engine ID** | For v3, as set on the device |

After saving, the server starts to poll. The values appear under **Latest telemetry** and **Attributes**.

Many devices at once: the device import from a CSV file has columns for SNMP host, port, version and community string.

## When something is wrong

| What you see | What to do |
|---|---|
| No values | The server must reach the device on UDP 161. Check community or the v3 user, and that the device allows the address of the server |
| Some keys are missing | The OID does not exist on this device. Test it with `snmpget` from the server |
