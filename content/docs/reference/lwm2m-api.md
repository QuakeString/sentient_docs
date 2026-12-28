+++
title = "LwM2M"
description = "Connect LwM2M devices: ports, security, what the device profile decides, commands and firmware updates."
aliases = ["/docs/user-guide/ssl/lwm2m-over-dtls/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
SENTIENT IIoT has an LwM2M server. It works with LwM2M 1.0, 1.1 and 1.2 devices and the TLV, JSON, SenML and CBOR formats.

## Ports

| Port (UDP) | For | Setting |
|---|---|---|
| 5685 | Devices without security | `LWM2M_BIND_PORT`; `LWM2M_ENABLED=false` turns it off |
| 5686 | Secured devices (DTLS) | `LWM2M_SECURITY_BIND_PORT`; `LWM2M_SECURITY_ENABLED=false` turns it off |
| 5687, 5688 | Bootstrap server, plain and secured | `LWM2M_BS_BIND_PORT`, `LWM2M_BS_SECURITY_BIND_PORT`; `LWM2M_BS_ENABLED=false` turns it off |

`LWM2M_TCP_ENABLED=true` adds TCP for devices that use it (`LWM2M_TCP_PORT`, 5685).

## Connect a device

1. Create a device profile with the transport type **LWM2M**. On its LwM2M tab, choose the objects and resources of the device, and for each one whether it is read or observed and whether its value is stored as telemetry or as a client attribute, under which key.
2. Create the device with this profile and give it **LwM2M credentials**. The **Endpoint Client Name** is the name the device sends when it registers.
3. Point the device to the server address and port, with the same endpoint name and keys.

The device registers, and the values of the chosen resources arrive as the profile says.

![A new device profile with the transport type LWM2M and its tabs](/images/st/device-profile-lwm2m.webp)

## Security

| Mode | The device has |
|---|---|
| No security | Only its endpoint name. For tests and closed networks |
| Pre-shared key | An identity and a key |
| Raw public key | A key pair; the server knows the public key |
| X.509 certificate | A certificate. `LWM2M_TRUSTED_CA_FILE` admits devices by their certificate authority |

The server's own key is created on first start, or read from `LWM2M_SERVER_PEM_CERT` and `LWM2M_SERVER_PEM_KEY`. The device profile shows the server's public key and certificate, to put into the device.

OSCORE (RFC 8613) protects messages on the plain port without DTLS, for devices that use it. It is on by default (`LWM2M_OSCORE_ENABLED`).

The bootstrap server gives a device the server accounts of its device profile, with the keys from its credentials.

## What works

| | |
|---|---|
| **Values** | Resources are read and observed as the profile says. Devices can also report unasked with the Send operation |
| **Shared attributes** | A change is written to the mapped resource of the device |
| **Commands** | RPC commands run LwM2M operations on the device: Read, WriteReplace, Execute, Observe, Discover and others. See [Commands to devices](/docs/user-guide/rpc/) |
| **Sleeping devices** | Commands for a device in queue mode, PSM or eDRX wait until it wakes |
| **Firmware and software** | A package assigned to the device or its profile is delivered through the Firmware Update and Software Management objects. `fw_state` and `sw_state` follow the update; `LWM2M_OTA_TIMEOUT_SECS` (one hour) ends an update that does not finish. See [OTA updates](/docs/user-guide/ota-updates/) |
| **Provisioning** | A device with an X.509 certificate can add itself if the profile allows it. See [Device provisioning](/docs/user-guide/device-provisioning/) |

Registrations are kept across a restart of the server.

## When a device does not connect

Each LwM2M device keeps a telemetry key `transportLog` that says what happened between it and the server: registration, the reads and observes, errors. Open the device, **Latest telemetry**, and read it there. `LWM2M_TRANSPORT_LOG=false` turns it off.

## Related

- [How to connect your device](/docs/reference/protocols/)
- [Device profiles](/docs/user-guide/device-profiles/)
- [Encrypted device connections](/docs/user-guide/mqtt-over-ssl/)
