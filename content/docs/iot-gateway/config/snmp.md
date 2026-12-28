+++
title = "SNMP connector"
description = "Poll network devices, UPS units and other SNMP agents with SENTIENT Gateway, and receive their traps and informs."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **SNMP** connector reads devices that have an SNMP agent: switches, routers, UPS units, printers, power distribution units and many sensors. It polls values by their OID, writes values, and receives the traps and informs the devices send by themselves. SNMP v1, v2c and v3 are supported.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **SNMP** as type and give it a name, then click **Add**.

## Add a device

Under **SNMP Devices**, click **Add device**.

| Setting | Meaning |
|---|---|
| **Device Name**, **Device profile** | Name and device profile in SENTIENT IIoT |
| **IP address / host**, **Port** | Address of the agent. The port is 161 by default |
| **SNMP version** | v2c by default. v3 uses a user instead of a community string |
| **Community** | For v1 and v2c, `public` by default. A key can use its own |

For v3, under **SNMPv3 security (USM)**:

| Setting | Meaning |
|---|---|
| **Security name** | The user set up on the agent |
| **Security level** | noAuthNoPriv: no authentication. authNoPriv: authenticated. authPriv: authenticated and encrypted |
| **Authentication protocol**, **Authentication key** | As set on the agent |
| **Privacy protocol**, **Privacy key** | As set on the agent, for authPriv |
| **Context name**, **Engine ID** | Leave empty for the default context and to read the engine ID from the agent |

Under **Advanced connection settings**: **Timeout (s)** (6 by default), **Poll Period (ms)**, **Connect Attempts** and **Wait After Failed (ms)**.

## Values

A device has lists for time series, attributes, attribute updates, RPC requests and notifications. Each key has a name, a **Method** and what the method addresses.

| Method | Reads or writes |
|---|---|
| `get`, `getnext` | One **OID**, for example `1.3.6.1.2.1.1.1.0` |
| `walk`, `table` | Everything under one OID |
| `multiget`, `multiwalk`, `bulkwalk` | A list of **OIDs** |
| `bulkget` | **Scalar OIDs** read once, and **Repeating OIDs** read up to **Max list size** times |
| `set` | Writes one OID. **Value Type** chooses the type; text when left on default |
| `multiset` | Writes several OIDs. **Mappings** give OID and value; `${attribute}` or `${name}` takes the value from the request |

The bulk methods need v2c or v3.

A key can have its own **Community** and **Timeout (s)**.

## Traps and informs

On the **Trap receiver** tab, switch on **Receive traps and informs**.

| Setting | Meaning |
|---|---|
| **Listen address** | `0.0.0.0` is every interface |
| **Listen port** | UDP 162 by default. In Docker, publish it as UDP (`162:162/udp`) |
| **Accepted communities** | Separated by commas. Empty accepts any |
| **SNMPv3 engine ID** | Only for an agent that is set up with a fixed receiver engine |

Then say per device what to keep. Under its notifications, a key has a **Trap OID** (the name of the notification, for example `1.3.6.1.6.3.1.1.5.3` for link down; a prefix takes everything under it; empty takes all) and the **OID** of the value to publish (empty publishes all values as one object). **Publish as** chooses time series or attribute.

A notification is matched to its device by the address it comes from. Informs are acknowledged.

## When something is wrong

| What you see | What to do |
|---|---|
| No answer | Check address, version and community. Many agents answer only to listed addresses |
| v3 fails | User, protocols and keys must be the same as on the agent |
| No traps | The receiver is off, the port is not published, or the device does not send to the gateway's address |
| A bulk method fails | The device is on v1. Use v2c or v3 |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
