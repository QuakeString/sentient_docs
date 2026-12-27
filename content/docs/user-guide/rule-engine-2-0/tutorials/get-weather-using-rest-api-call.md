+++
title = "Call another system"
description = "Ask a web service for data from the rule chain, or tell another system that something happened."
aliases = ["/docs/user-guide/rule-engine-2-0/tutorials/integration-with-telegram-bot/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The **rest api call** node sends an HTTP request from the rule chain. Two uses:

- **Ask**: get a value from a web service and save it with the device, for example the weather outside.
- **Tell**: send a message to another system when something happens, for example to a chat service or a maintenance system.

## Before you start

Do the steps of [Your first rule chain](/docs/user-guide/rule-engine-2-0/re-getting-started/) once: there you make a rule chain of your own, link it to a device profile and send a value. The scripts on this page are written in Rhai. In each script node, choose **Rhai** as language.

![The finished rule chain: rest api call with its Success and Failure outputs](/images/st/rule-chain-rest-call.webp)

## Ask: outdoor weather for a building

**Input** → **message type switch** → (Post telemetry) → **rest api call** → (Success) → **script** transformation → (Success) → **save time series**

1. Add **rest api call**:

| Setting | Value |
|---|---|
| Endpoint URL pattern | `https://weather.example.com/v1/now?city=Pune` |
| Request method | GET |
| Headers | What the service asks for, for example its key |

In the address and the headers, `${...}` takes a value from the metadata of the message, for example `${deviceName}`.

2. The answer of the service becomes the data of the message. Add a **script** transformation that keeps what you want:

```rhai
let out = #{outdoorTemperature: msg.outdoor.temperature, outdoorHumidity: msg.outdoor.humidity};
#{msg: out, metadata: metadata, msgType: msgType}
```

3. Link it to **save time series**.

The call is made for every message of the device. For a value that changes slowly, such as the weather, let a **generator** node start the chain every ten minutes in place of the device's messages.

## Tell: a message when an alarm is raised

After a **create alarm** node, link **Created** to a **rest api call** node with the method POST and the address of the other system. The data of the message is sent as the body. Shape it with a **script** transformation first, as the other system wants it:

```rhai
let text = "High temperature on " + metadata.deviceName;
#{msg: #{text: text}, metadata: metadata, msgType: msgType}
```

For email, SMS and chat services, [notifications](/docs/user-guide/notifications/) are the simpler way: no rule chain is needed.

## After the call

| Link | When | What the message holds |
|---|---|---|
| **Success** | The service answered with 2xx | The answer as data; `status`, `statusCode` and the answer's headers in the metadata |
| **Failure** | No answer, or an error code | The data as before; `error` in the metadata, and the answer of the service in `error_body` |

## Which addresses can be called

A rule chain may call services on the internet and machines in your plant network. It may not call the server itself (`localhost`) or its databases; such a call leaves on **Failure** with the reason in `error`.

## Related

- [rest api call node](/docs/user-guide/rule-engine-2-0/nodes/external/rest-api-call/)
