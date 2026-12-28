+++
title = "BACnet connector"
description = "Read and write BACnet/IP devices in a building, such as air handling units, chillers and meters, with SENTIENT Gateway."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **BACnet** connector lets the gateway take part in a BACnet/IP network. It finds the controllers of a building, reads their objects, such as temperatures, set points and states, and writes to them.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **BACnet** as type and give it a name, then click **Add**.

## Application

The gateway is itself a device in the BACnet network. The **Application** tab says how it appears there.

| Setting | Meaning |
|---|---|
| **Object Name** | Name of the gateway in the BACnet network |
| **Host**, **Port** | Address of the gateway's network interface in the BACnet network, and the UDP port, usually 47808 |
| **Network mask** | Mask of that network. Needed so that broadcasts reach the devices |
| **Object ID** | Device instance number of the gateway. It must be unique in the network |
| **Vendor ID** | Vendor number the gateway reports |

Under **Advanced settings**: **APDU Length**, **Segmentation**, **Network number** and **Discovery timeout**, the time the connector searches for devices.

A gateway in Docker must be in the same network as the controllers to see their broadcasts. Run it with the host network.

## Devices

On the **Devices** tab, click **Add device**.

| Setting | Meaning |
|---|---|
| **Device name**, **Device profile** | Name and device profile in SENTIENT IIoT |
| **Host**, **Port**, **Network mask** | Address of the controller |
| **Poll period (ms)** | How often its objects are read |
| **Alternative responses address** | Under **Advanced configuration settings**, for a controller that answers from another address |

## Values

A device has the lists **Time series**, **Attributes**, **Attribute updates** and **RPC methods**. Each key has a platform side and a connector side.

| Setting | Meaning |
|---|---|
| **Key** | Name of the value in SENTIENT IIoT. For RPC: **Method** |
| **Object ID** | Type and instance of the object, for example analog input 1 |
| **Property ID** | The property to read, usually present value |
| **Request Type** | For RPC: read property or write property |
| **Request timeout (ms)** | How long to wait for the controller |

## Write to a device

- A key under **Attribute updates** writes the object when the shared attribute changes.
- A key under **RPC methods** with request type write property lets a dashboard write a value.

Many controllers accept a write only for objects that are made writable in the controller.

## When something is wrong

| What you see | What to do |
|---|---|
| No device answers | Check host, network mask and port of the **Application** tab. In Docker, use the host network |
| One device answers, others do not | They are behind a BACnet router: set the **Network number**, or the alternative responses address |
| A write is refused | The object is read-only in the controller, or a higher priority holds it |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
