+++
title = "REST API"
description = "How a program works with SENTIENT IIoT as a user: sign in, API keys, and the page that lists every call."
aliases = ["/docs/reference/rest-client/", "/docs/reference/python-rest-client/", "/docs/reference/dart-client/", "/docs/api/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Everything the web interface does, a program can do too, over the REST API: create devices, read values, send commands, manage users. The device APIs ([MQTT](/docs/reference/mqtt-api/), [HTTP](/docs/reference/http-api/)) are for devices; this one is for programs that act as a user.

## The list of all calls

Open `http://<address of SENTIENT IIoT>/swagger-ui/`. The page lists every call with its parameters and lets you try it. If you are signed in to SENTIENT IIoT in the same browser, the page is signed in too.

## Sign in

A program signs in like a user and gets a token:

```bash
curl -X POST http://localhost:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "<email>", "password": "<password>"}'
```

```json
{"token": "eyJ...", "refreshToken": "eyJ..."}
```

Send the token with every call, in the header `X-Authorization: Bearer <token>`. When it has run out, get a new one with `POST /api/auth/token` and `{"refreshToken": "..."}`.

## API keys

For a program that runs for a long time, an API key is better than a password. Create one in your profile under **API keys**; it has the rights of its user and can have an end date. Send it as:

```text
X-Authorization: ApiKey <key>
```

See [API keys](/docs/user-guide/security/api-keys/).

## Examples

The id of a device is in the address of its page and in its details (**Copy device Id**).

```bash
# which keys does the device have
curl -H "X-Authorization: Bearer $TOKEN" \
  http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/keys/timeseries

# latest values
curl -H "X-Authorization: Bearer $TOKEN" \
  "http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/values/timeseries?keys=temperature,pressure"

# history between two times, in milliseconds
curl -H "X-Authorization: Bearer $TOKEN" \
  "http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/values/timeseries?keys=temperature&startTs=1798400000000&endTs=1798404000000&limit=100"

# set a shared attribute
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"interval": 30}' \
  http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/attributes/SHARED_SCOPE

# send a command and wait for the answer
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"method": "setSpeed", "params": {"rpm": 1200}, "timeout": 5000}' \
  http://localhost:8080/api/rpc/twoway/<device id>
```

Latest values come back like this:

```json
{"data": {"temperature": [{"ts": 1798404412270, "value": 21.5}]}}
```

## Live values

For values that must arrive as they change, use the WebSocket API in place of asking again and again. For AI assistants and agents there is the [MCP server](/docs/ai/mcp/).

## Related

- [API keys](/docs/user-guide/security/api-keys/)
- [How to connect your device](/docs/reference/protocols/)
