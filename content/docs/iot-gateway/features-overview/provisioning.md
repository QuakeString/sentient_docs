+++
title = "Gateway provisioning"
description = "Let a new gateway register itself in SENTIENT IIoT with the provision key and secret of a device profile."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
Normally you add a gateway in SENTIENT IIoT and give it its access token. With provisioning it is the other way round: a new gateway registers itself and receives its credentials. This is for series of identical gateways that are prepared before it is known where they go.

## How it works

1. In SENTIENT IIoT, open the [device profile](/docs/user-guide/device-profiles/) for your gateways and switch on device provisioning. The profile gets a **provision device key** and a **provision device secret**.
2. Give both to the gateway instead of an access token.
3. At its first start the gateway registers, SENTIENT IIoT creates the device and returns the credentials. The gateway stores them and uses them from then on.

## With Docker

```yaml
    environment:
      - host=<address of SENTIENT IIoT>
      - port=1883
      - ST_GW_PROVISIONING_DEVICE_KEY=<provision device key>
      - ST_GW_PROVISIONING_DEVICE_SECRET=<provision device secret>
      - ST_GW_PROVISIONING_DEVICE_NAME=Gateway line 4
```

| Variable | Meaning |
|---|---|
| `ST_GW_PROVISIONING_DEVICE_KEY`, `ST_GW_PROVISIONING_DEVICE_SECRET` | From the device profile. Both are needed |
| `ST_GW_PROVISIONING_DEVICE_NAME` | Name of the new gateway. Without it SENTIENT IIoT chooses one |
| `ST_GW_PROVISIONING_DEVICE_ACCESS_TOKEN` | The gateway proposes its own access token |
| `ST_GW_PROVISIONING_DEVICE_USERNAME`, `..._PASSWORD`, `..._CLIENT_ID` | The gateway proposes MQTT user name, password and client ID instead |

Registering with a certificate that the gateway makes itself is not supported. For certificates, install the certificate on the gateway and choose TLS with private key under security.

## Start again

The gateway keeps the received credentials in its data folder. To register it anew, call the service method `gateway_remove_provisioned_credentials`, or delete the data volume, and remove the old device in SENTIENT IIoT.

## Related

- [Device provisioning](/docs/user-guide/device-provisioning/)
- [Service methods of the gateway](/docs/iot-gateway/guides/how-to-use-gateway-rpc-methods/)
