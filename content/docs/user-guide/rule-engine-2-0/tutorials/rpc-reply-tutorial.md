+++
title = "Answer a request of a device"
description = "Let a device ask the server for a value and get the answer from the rule chain."
aliases = ["/docs/user-guide/rule-engine-2-0/tutorials/rpc-request-tutorial/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A device can ask the server a question: what is my limit, what time is it, may I start. The question arrives in the rule chain as an RPC request from the device, and the rule chain answers.

## Before you start

Do the steps of [Your first rule chain](/docs/user-guide/rule-engine-2-0/re-getting-started/) once: there you make a rule chain of your own, link it to a device profile and send a value. The scripts on this page are written in Rhai. In each script node, choose **Rhai** as language.

## The rule chain

![The finished rule chain: a request from the device is answered by the rpc call reply node](/images/st/rule-chain-rpc-reply.webp)

**Input** → **message type switch** → (RPC Request from Device) → **script** transformation → (Success) → **rpc call reply**

1. From **Transformation**, add a **script** node `Build answer`:

```rhai
let answer = #{};
if msg.method == "getLimit" {
    answer = #{limit: 80, unit: "C"};
} else {
    answer = #{error: "unknown method"};
}
#{msg: answer, metadata: metadata, msgType: msgType}
```

2. From **Action**, add **rpc call reply**. Leave its settings as they are.
3. Link the switch to the script with **RPC Request from Device**, and the script to **rpc call reply** with **Success**.

The request holds `method` and `params`. Whatever the script puts in `msg` is sent back to the device.

## Try it

Over MQTT, the device subscribes to `v1/devices/me/rpc/response/+` and publishes to `v1/devices/me/rpc/request/1`:

```json
{"method": "getLimit", "params": {}}
```

It receives on `v1/devices/me/rpc/response/1`:

```json
{"limit": 80, "unit": "C"}
```

## The other direction

A command from a dashboard or a rule to the device needs no rule of its own: see [RPC](/docs/user-guide/rpc/). The device answers it as described in the [MQTT device API](/docs/reference/mqtt-api/#answer-commands-rpc).
