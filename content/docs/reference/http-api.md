+++
title = "HTTP device API"
description = "Send telemetry and attributes and read attributes from a device with plain HTTP requests."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A device can send its data with HTTP requests. This suits devices that send rarely, scripts and quick tests. The access token of the device is part of the address.

All addresses start with `http://<address of SENTIENT IIoT>/api/v1/<access token>`.

## Send telemetry

```bash
curl -X POST http://localhost:8080/api/v1/<access token>/telemetry \
  -H "Content-Type: application/json" \
  -d '{"temperature": 21.5, "running": true, "mode": "auto"}'
```

The answer is `200` with an empty body. With your own time in milliseconds:

```json
{"ts": 1798404352273, "values": {"temperature": 20.1}}
```

Several readings in one request are a list of those.

## Send attributes

```bash
curl -X POST http://localhost:8080/api/v1/<access token>/attributes \
  -H "Content-Type: application/json" \
  -d '{"firmware": "1.4.2", "serial": "A-100"}'
```

They become client attributes of the device.

## Read attributes

```bash
curl "http://localhost:8080/api/v1/<access token>/attributes?clientKeys=firmware&sharedKeys=interval,target"
```

```json
{"client": {"firmware": "1.4.2"}, "shared": {"interval": 30, "target": 55.5}}
```

Without keys, all client and shared attributes come back.

## Who am I

```bash
curl http://localhost:8080/api/v1/<access token>/device-info
```

returns `deviceId`, `deviceName`, `deviceType`, the device profile, the tenant and the customer.

## Firmware and software

`GET .../firmware?title=<title>&version=<version>` returns the package assigned to the device; `.../software` likewise. With `size` and `chunk` it returns one part. `404` means nothing is assigned. See [OTA updates](/docs/user-guide/ota-updates/).

## Commands

HTTP is a poor fit for commands, because the device would have to ask all the time. In this release:

- A command from the server to the device is not delivered over HTTP. `GET .../rpc/<request id>` answers `204` at once.
- `POST .../rpc` with `{"method": "...", "params": {...}}` hands a request of the device to the rule chain and answers `202`. The result is not returned in the same request.

A device that must receive commands or changed settings at once should use [MQTT](/docs/reference/mqtt-api/). A device on HTTP can read its shared attributes at each cycle instead.

## Answers

| Code | Meaning |
|---|---|
| `200` | Taken |
| `400` | The body is not valid JSON; the answer names the place |
| `401` | The access token is not known: `{"error":"Invalid access token"}` |

`GET /api/v1/health` shows whether the HTTP interface for devices is up.

## Related

- [How to connect your device](/docs/reference/protocols/)
- [REST API](/docs/reference/rest-api/) for programs that work with SENTIENT IIoT as a user
