+++
title = "Modbus connector"
description = "Read and write Modbus TCP, RTU and ASCII devices with SENTIENT Gateway: meters, drives, PLCs and remote I/O."
aliases = ["/docs/iot-gateway/guides/how-to-connect-modbus-device/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
{{ video(n="2.4") }}

The **Modbus** connector reads and writes devices that speak Modbus: energy meters, drives, temperature controllers, PLCs, remote I/O. It works over the network (TCP, UDP, TLS) and over an RS-485 or RS-232 cable (RTU, ASCII). One connector can poll many devices; each one is a device in SENTIENT IIoT.

The gateway can also act as a Modbus server itself, so that another system reads values from it.

## What you need

- The IP address of the device and its port (usually **502**), or the serial port it is wired to with baud rate and parity.
- Its **unit ID** (slave ID).
- Its register list from the manual: where each value is, and in which format.

**Count the addresses right.** Many manuals start at 40001. SENTIENT IIoT starts at zero: register 40001 is address `0`, register 40003 is address `2`.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector. The type is **Modbus**. Give it a name and switch the default values off, then click **Add**.

## Add a device

Open the **Client** tab and click **Add Slave**. The **Master (Client)** dialog opens.

| Setting | Meaning |
|---|---|
| **TCP**, **UDP** or **Serial** | How the device is connected |
| **Host**, **Port** | For the network: IP address or host name, and the port |
| **Port** | For a cable: the serial port. Pick one the gateway found, or type its path |
| **Baudrate**, **Bytesize**, **Stopbits**, **Parity** | For a cable: the same values as set in the device |
| Framer | **Socket**, **RTU** or **ASCII**. Needed when a serial device sits behind a network converter |
| **Unit ID** | The Modbus address of the device, 1 to 247 |
| **Device name**, **Device profile** | Name and [device profile](/docs/user-guide/device-profiles/) of the device in SENTIENT IIoT |
| Poll period | How often, in milliseconds, the values are read |
| **Send data only on change** | Send a value only when it differs from the last one |

### On an RS-485 cable

Click the serial port field to see the ports of the gateway. **Detect** searches the cable for you: **Quick** tries common settings and unit IDs 1 to 32, **Thorough** tries every baud rate and parity and unit IDs 1 to 247. **Use these settings** fills in what answered.

If the gateway runs in Docker, it only sees a serial port that the compose file passes to the container with `devices:`. The dialog tells you what to add.

### Advanced connection settings

| Setting | Meaning |
|---|---|
| **Connection timeout (s)** | How long to wait for the device |
| **Byte order**, **Word order** | How the device arranges the bytes of a 32-bit or 64-bit value. See below |
| **TLS Connection** | Modbus over TLS, with the paths of the certificate files on the gateway |
| **Retries**, **Retries on empty**, **Retries on invalid** | Whether to ask again when the answer is missing, empty or broken |
| **Connect attempt time (ms)**, **Connect attempt count**, **Wait after failed attempts (ms)** | How hard to retry when the device does not answer |

## Add the values

Under **Values**, a device has four lists:

| List | Use |
|---|---|
| **Time series** | Values read on every poll and saved as telemetry |
| **Attributes** | Values read and saved as client attributes, for things that rarely change |
| **Attribute updates** | Changing a shared attribute in SENTIENT IIoT writes it to the device |
| **RPC requests** | Methods a dashboard calls to read or write a value |

Each key has:

| Column | Meaning |
|---|---|
| **Key** | Name of the value in SENTIENT IIoT |
| **Data Type** | `16int`, `16uint`, `32int`, `32uint`, `32float`, `64int`, `64uint`, `64float`, `8int`, `8uint`, `16float`, `bits`, `bytes` or `string` |
| **Func. Code** | 01 Read Coils, 02 Read Discrete Inputs, 03 Read Multiple Holding Registers, 04 Read Input Registers. For writes: 05, 06, 15, 16 |
| **Obj. Count** | Number of registers. Filled in from the data type: 1 for 16 bit, 2 for 32 bit, 4 for 64 bit |
| **Address** | Register address, counted from 0 |

For many values, open the full screen list. Select a row and pull its corner down: the names and addresses count up by themselves. You can also import the list from a file. See [Key sheets](/docs/iot-gateway/key-sheets/).

Click **Apply**, **Add**, and **Save**. The connector starts, and the list shows live values beside each key.

## Strange values: byte and word order

A 32-bit value takes two registers. Devices differ in the order of its four bytes, so a correct setup can still show numbers that make no sense. As a rule of thumb, meters and instruments use big-endian for both; PLCs usually swap the words.

SENTIENT IIoT finds the order for you:

1. Open the device and its **Advanced connection settings**.
2. Click **Detect order**, type the **Register address** of a value you know, for example a voltage, and click **Read**.
3. The gateway reads the value once and shows it in all four orders. Nothing is written to the device.
4. Click **Use** on the row with the sensible number, then **Apply** and **Save**.

If no order gives a sensible number, the address is probably one register off. **Which order?** explains the four orders.

## Write to a device

- Add a key under **Attribute updates** to write whenever a shared attribute changes.
- Add a key under **RPC requests** to let a dashboard call it with a value.
- Or tick read keys in the list and use [Add to RPC write](/docs/iot-gateway/rpc-write/).

Use function code 05 or 15 for coils and 06 or 16 for holding registers.

## The gateway as a Modbus server

Open the **Server** tab and switch on **Enable server**. The gateway then provides the values of all its connectors to other systems, such as a PLC or a SCADA system, over TCP, UDP or a serial line. This needs gateway 4.23.0 and SENTIENT 4.4.3.34 or newer.

1. Under **Connection**, set the port and unit ID.
2. Under **Register map**, click **Add tags** and tick the values. Each value gets its registers.
3. To let clients write a holding register or a coil, set its access to **Read and write**, and choose the write method and the limits. Input registers and discrete inputs are always read only.
4. Click **Save**. **Clients** shows who is connected.

## When something is wrong

| What you see | What to do |
|---|---|
| No values at all | Check the IP address, port and unit ID. On a cable, check baud rate, parity and the A/B wires |
| Numbers that make no sense | Use **Detect order** |
| Every value is one position off | The manual counts from 1 or from 40001. Subtract accordingly |
| Some keys fail, others work | The register does not exist, or the function code is wrong: 03 for holding registers, 04 for input registers |
| The serial port is marked **No access** | Give the gateway's user access to the port's group; the dialog names the group |

## Related

- [Key sheets](/docs/iot-gateway/key-sheets/)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
- [Serial connector](/docs/iot-gateway/config/serial/) for devices with their own serial protocol
