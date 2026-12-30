+++
title = "OPC UA connector"
description = "Connect SENTIENT Gateway to an OPC UA server: find the server, browse its tags, tick what you need, and write back."
aliases = ["/docs/iot-gateway/guides/how-to-connect-opc-ua-device-to-sentient-ce/", "/docs/iot-gateway/guides/how-to-connect-opcua-server/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
{{ video(n="2.5") }}

Many machines and control systems have an OPC UA server. With OPC UA you do not need addresses: the server has a list of all its tags. The gateway reads this list and shows it to you. You tick what you want, and SENTIENT IIoT makes the devices.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **OPC UA** as type and give it a name. Switch the default values off, then click **Add**.

## Find the server

Open the **Client** tab and click **Discover**.

- You know the address: type it, for example `opc.tcp://192.168.1.40:4840`.
- You do not know it: click **Scan network**. The gateway searches its own networks on port 4840. A gateway in Docker sees only the container network, so enter yours under **Network to scan**, such as `192.168.1.0/24` or `192.168.1.10-50`. A server on another port needs its address typed in.

Pick the server from the list. On the right you see what is inside it.

## Pick the tags

1. Open the folders of the server.
2. Tick a folder: it becomes a device. **Select all** takes all its tags too.
3. Do the same for other folders. You can also search for a tag by its name.
4. Click **Apply**. The address and the security setting are filled in for you.

Under **Data mapping** you now find one entry per device. Click **Save**. After a few seconds the status of the connector turns green, and the devices appear under **Devices**. The values come in by themselves each time they change.

## Client settings

| Setting | Meaning |
|---|---|
| **Endpoint URL** | Address of the server, `opc.tcp://host:port/path` |
| **Timeout** | Time in milliseconds to wait for the connection |
| **Security policy** | The security the server asks for. Filled in by **Discover** |
| Security | **Anonymous**, **Username and Password**, or certificate files. Paths are on the gateway machine |
| **Enable subscription** | On: the server reports each change by itself. Off: the gateway reads every **Poll period (ms)** |
| **Scan period (ms)** | How often the gateway looks for new and removed nodes |
| **Sampling interval (ms)** | With subscriptions: how often the server checks the tags for changes |
| **Show map** | Write the found nodes to the gateway log |

## A device by hand

In **Data mapping**, click **Add mapping**.

| Setting | Meaning |
|---|---|
| **Device node** | The node that stands for the device. Paths of its keys can be relative to it |
| **Name**, **Profile name** | Name and device profile in SENTIENT IIoT. Each is a **Constant**, or read from the server by **Path** or **Identifier** |
| **Time series**, **Attributes** | The tags to read. Each key is a **Path** (relative to the device node), an **Identifier** such as `ns=2;i=13` or `ns=3;s=Compressor1.Pressure`, or a **Constant** |
| **Attribute updates** | Changing a shared attribute writes the tag |
| **RPC methods** | Methods of the server that a dashboard may call, with their arguments |
| **Scheduled method calls** | Methods the gateway calls by itself |

The browse button beside **Time series** and **Attributes** opens the tag list of the server again, so you rarely type an identifier.

## Scheduled method calls

Some machines give values only as the answer of a method. Under **Scheduled method calls**, click **Add method call**:

| Setting | Meaning |
|---|---|
| **Method name**, **Object node** | The method, and the object that holds it. Leave the object empty when the method is directly under the device node |
| **Call every** | How often. Empty uses the poll period of the server. The shortest period is 100 ms |
| **Arguments** | Type and value of each input |
| **Use the answer only when** | For methods that report success in one of their outputs: use the answer only when that output has the given value |
| **Keys** | Which output each key reads, counted from 0, with **Data type**, and for packed data **Byte offset**, **Length**, **Byte order** and **Bit** |

## Write to the server

- **Attribute updates**: add a key with the tag to write. Changing the shared attribute in SENTIENT IIoT writes it.
- Or tick read keys and use [Add to RPC write](/docs/iot-gateway/rpc-write/).

## The gateway as an OPC UA server

Open the **Server** tab and switch on **Enable server**. The gateway then provides the values of all its connectors to OPC UA clients, such as a SCADA system or a historian. This needs gateway 4.23.0 and SENTIENT 4.4.3.34 or newer.

1. Under **Security**, set a user name and password, and choose the security policies.
2. Under **Tags**, click **Add tags** and tick the values.
3. To let clients write a tag, set its access to **Read and write**, and choose the write method and the limits.
4. Click **Save**. Enter the endpoint URL shown under **Connection** in the client.
5. When the client connects for the first time, open **Clients** and click **Trust** beside its certificate.

The **Client** and **Data mapping** tabs can stay empty when you use only the server.

## When something is wrong

| What you see | What to do |
|---|---|
| **Scan network** finds nothing | The server is in another network or on another port. Enter the network, or type the address |
| The connection is refused | The server asks for another security policy, a user, or it must first trust the gateway's certificate. Check the settings of the server |
| A device appears but has no values | Its tags were not ticked, or the user may not read them |
| Values come late | Switch on **Enable subscription**, or shorten the poll period |
| A renamed device | Rename it in SENTIENT IIoT at any time; the data keeps coming |

## Related

- [Key sheets](/docs/iot-gateway/key-sheets/)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
