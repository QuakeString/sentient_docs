+++
title = "Encrypted device connections"
description = "Switch on MQTT over TLS, CoAP over DTLS and HTTPS for devices, and give the server its certificate."
aliases = ["/docs/user-guide/coap-over-dtls/", "/docs/user-guide/ssl/http-over-ssl/", "/docs/user-guide/ssl/http-transport-over-ssl/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Without encryption, the values and the access token of a device travel in clear text. Inside a closed plant network that can be acceptable. Over the internet or a shared network, use the encrypted ports.

| Protocol | Plain | Encrypted |
|---|---|---|
| MQTT | 1883 | **8883** (MQTT over TLS) |
| CoAP | UDP 5683 | UDP **5684** (CoAP over DTLS) |
| HTTP | the port of the web interface | HTTPS |

Two things are needed for each: a certificate for the server, and the switch in the settings.

## 1. The certificate of the server

Get a certificate for the name under which devices reach the server, from your certificate authority, or make your own for a test. The system administrator of the server gives the files to SENTIENT IIoT with environment variables:

| For | Variables |
|---|---|
| MQTT over TLS | `MQTT_SSL_PEM_CERT`, `MQTT_SSL_PEM_KEY`, and `MQTT_SSL_PEM_CA` to check client certificates |
| CoAP over DTLS | `COAP_SSL_PEM_CERT`, `COAP_SSL_PEM_KEY` |
| HTTPS | `SSL_PEM_CERT`, `SSL_PEM_KEY` |

Each is the path of a PEM file. In Docker, mount the folder with the files into the container and set the variables in the compose file, then start the stack again. See [Server settings](/docs/operations/settings/).

## 2. Switch it on

Sign in as system administrator and open **Settings**, **Device connectivity**. For **MQTTs**, **COAPs** and **HTTPs**, switch the protocol on and, if devices reach the server under another name or port than the server itself knows, enter **Host** and **Port**. These values are also what the device's **Check connectivity** window shows in its example commands.

An encrypted port starts only when it is switched on and its certificate files can be read. Open the port in the firewall and, in Docker, publish it.

## 3. Connect a device

```bash
mosquitto_pub -h iot.example.com -p 8883 --cafile ca.pem \
  -u <access token> -t v1/devices/me/telemetry -m '{"temperature": 21.5}'
```

`--cafile` is the certificate of the authority that signed the server's certificate. With a certificate from a public authority, the device usually has it already.

The device still signs in with its own [credentials](/docs/user-guide/device-credentials/). With an X.509 certificate, TLS does both: it encrypts, and it identifies the device.

## When something is wrong

| What you see | What to do |
|---|---|
| The port does not answer | The protocol is not switched on, the certificate files cannot be read, or the port is not open. The server log says why the port did not start |
| "certificate verify failed" on the device | The device does not know the authority, or the name in the certificate is not the name the device connects to |
| It works with `--insecure` only | The same. Fix the name or the authority, and do not ship devices with the check switched off |

## Related

- [Device credentials](/docs/user-guide/device-credentials/)
- [Ports](/docs/operations/ports/)
