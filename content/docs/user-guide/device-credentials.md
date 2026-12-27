+++
title = "Device credentials"
description = "How a device proves who it is: access token, MQTT user name and password, or an X.509 certificate."
aliases = ["/docs/user-guide/access-token/", "/docs/user-guide/basic-mqtt/", "/docs/user-guide/certificates/", "/docs/user-guide/ssl/http-access-token/", "/docs/user-guide/ssl/coap-access-token/", "/docs/user-guide/ssl/coap-x509-certificates/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Every device signs in with its own credentials. SENTIENT IIoT knows three kinds. You see and change them on the device's page with **Manage credentials**.

| Credentials type | The device presents | Use for |
|---|---|---|
| **Access token** | One text of up to 32 characters | Most devices. Works with MQTT, HTTP and CoAP |
| **MQTT Basic** | Client ID, user name and password | MQTT devices and programs that expect a user name and a password |
| **X.509 certificate** | A client certificate over TLS | Devices that must be identified without a shared secret |

## Access token

A new device gets a random access token. **Copy access token** in the device's details puts it on the clipboard.

- MQTT: the token is the user name; there is no password.
- HTTP and CoAP: the token is part of the address, `/api/v1/<access token>/telemetry`.

To use a token of your own, for example one that is already programmed into the device, open **Manage credentials** and type it. To lock out a device whose token leaked, type or generate a new one: the old one stops working at once.

## MQTT Basic

Choose **MQTT Basic** as **Credentials type** and fill in **Client ID**, **User Name** and **Password**. At least the client ID or the user name is needed. **Generate** makes random values.

The device must then connect with exactly these values. If you give only a client ID, the device is known by its client ID alone.

## X.509 certificate

The device has its own certificate and private key. It connects on the TLS port and presents the certificate; SENTIENT IIoT knows the device by it.

1. Make a certificate and a key for the device, for example:

```bash
openssl req -x509 -newkey rsa:2048 -nodes -days 3650 \
  -keyout device-key.pem -out device-cert.pem -subj "/CN=Oven 1"
```

2. In **Manage credentials**, choose **X.509** and paste the content of `device-cert.pem` under **Certificate in PEM format**.
3. Let the device connect to port 8883 with certificate and key:

```bash
mosquitto_pub -h <address of SENTIENT IIoT> -p 8883 --cafile server-ca.pem \
  --cert device-cert.pem --key device-key.pem \
  -t v1/devices/me/telemetry -m '{"temperature": 21.5}'
```

The TLS port must be switched on first: see [Encrypted device connections](/docs/user-guide/mqtt-over-ssl/).

For many devices with certificates of one authority, the device profile can recognise and create them by the certificate chain: see [Device provisioning](/docs/user-guide/device-profiles/#device-provisioning).

## Good to know

- An access token alone does not encrypt anything. On a network you do not control, use the TLS ports as well.
- Devices behind [SENTIENT Gateway](/docs/iot-gateway/) need no credentials of their own. Only the gateway signs in.
- Credentials can be set for many devices at once with the [device import](/docs/user-guide/bulk-provisioning/).
