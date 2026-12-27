+++
title = "Commands to devices (RPC)"
description = "Send a command to a device from a dashboard, a rule or a program, and get its answer."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="2.8") }}

A **command**, or RPC call, tells a device to do something: start, stop, set a speed, write a set point. The device gets a method name and parameters, and can send an answer back.

## From a dashboard

Control widgets send commands: switches, buttons, sliders, knobs and value inputs. In the widget, choose the device, and under its behaviour **Execute RPC** with the **method** and what to send as its value. See [Control widgets](/docs/user-guide/dashboards/).

For machines behind SENTIENT Gateway, the method names are the write keys of the connector. See [Write values to devices](/docs/iot-gateway/rpc-write/).

## What the device gets

Over MQTT, on `v1/devices/me/rpc/request/<request id>`:

```json
{"method": "setSpeed", "params": {"rpm": 1200}}
```

and it answers on `v1/devices/me/rpc/response/<request id>`. See the [MQTT device API](/docs/reference/mqtt-api/#answer-commands-rpc).

## One-way and two-way

| Kind | The caller |
|---|---|
| **One-way** | Does not wait. The command is sent, and that is all |
| **Two-way** | Waits for the answer of the device, up to the timeout |

## From a program

```bash
# two-way: waits for the answer
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"method": "setSpeed", "params": {"rpm": 1200}, "timeout": 5000}' \
  http://localhost:8080/api/rpc/twoway/<device id>

# one-way
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"method": "beep", "params": {}}' \
  http://localhost:8080/api/rpc/oneway/<device id>
```

The two-way call returns what the device answered, for example `{"ok": true, "speed": 1200}`. `timeout` is in milliseconds.

## From a rule chain

The **rpc call request** node sends the message as a command to its device: the data must hold `method` and `params`. Use it to react by itself, for example to stop a pump when a tank is full.

## A request from the device

In the other direction, a device can ask the server something. See [Answer a request of a device](/docs/user-guide/rule-engine-2-0/tutorials/rpc-reply-tutorial/).

## When a command does not arrive

| What you see | What to do |
|---|---|
| Timeout | The device is offline, did not subscribe to the request topic, or did not answer on the response topic with the same request id |
| The widget shows an error at once | The user may not send commands to this device: check the [role](/docs/administration/roles/) |
| Works over MQTT, not over HTTP | Commands are not delivered to devices that use HTTP. See the [HTTP device API](/docs/reference/http-api/#commands) |

Every command is recorded in the [audit log](/docs/user-guide/audit-log/) as **RPC call**.
