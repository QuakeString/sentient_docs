+++
title = "CoAP device API"
description = "Send telemetry and attributes and receive commands with CoAP, for small and battery powered devices."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
CoAP is a light protocol over UDP for small devices. SENTIENT IIoT listens on UDP port **5683**, and on the DTLS port when certificates are set up.

All resources start with `coap://<address of SENTIENT IIoT>/api/v1/<access token>`.

| Resource | Method | Use |
|---|---|---|
| `/telemetry` | POST | Send telemetry |
| `/attributes` | POST | Send client attributes |
| `/attributes` | GET | Read attributes, with `clientKeys` and `sharedKeys` as query |
| `/attributes` | GET with Observe | Be told when a shared attribute changes |
| `/rpc` | GET with Observe | Receive commands |
| `/rpc/<request id>` | POST | Answer a command |
| `/rpc` | POST | Send a request of the device to the rule chain |
| `/claim` | POST | Make the device claimable |
| `/firmware`, `/software` | GET | Download the assigned package, block by block |

The messages are the same JSON as in the [MQTT device API](/docs/reference/mqtt-api/).

## Examples

With the `coap-client` tool of libcoap:

```bash
# send telemetry
coap-client -m post -t json -e '{"temperature": 21.5}' \
  coap://localhost/api/v1/<access token>/telemetry

# read attributes
coap-client -m get "coap://localhost/api/v1/<access token>/attributes?clientKeys=firmware&sharedKeys=interval"

# wait for commands for 60 seconds
coap-client -m get -s 60 coap://localhost/api/v1/<access token>/rpc
```

## Good to know

- Large messages are sent in blocks (block-wise transfer), in both directions.
- In the device profile, CoAP devices can use Protobuf in place of JSON, and Efento sensors are supported with their own format.
- CoAP over TCP and WebSocket can be switched on by the administrator of the server.

## Related

- [How to connect your device](/docs/reference/protocols/)
- [CoAP over DTLS](/docs/user-guide/coap-over-dtls/)
