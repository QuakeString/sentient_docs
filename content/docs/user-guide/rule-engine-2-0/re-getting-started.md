+++
title = "Your first rule chain"
description = "Make a rule chain, link it to a device profile, send a value and watch it pass through the nodes."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="5.3") }}

A rule chain decides what happens with every message of a device: save it, check it, change it, raise an alarm, tell another system. On this page you make a small one and watch a value pass through it.

## 1. Make a rule chain

1. Open **Rule chains** and click **Add rule chain**. Name it `Oven line` and add it.
2. Click the rule chain to open it. On the left is the list of nodes, in the middle the drawing with the **Input** node.

Do not change the **Root Rule Chain** for a test. It handles all devices that have no rule chain of their own.

## 2. Add the nodes

1. From **Filter**, pull **message type switch** into the drawing. It sorts messages by what they are.
2. From **Action**, pull **save time series** into the drawing.
3. Pull a line from **Input** to the switch.
4. Pull a line from the switch to **save time series**. A list of link labels opens: choose **Post telemetry**.
5. Click the tick to save the rule chain.

Now telemetry is saved, and nothing else happens. That is the smallest rule chain that is of use.

## 3. Link it to devices

A rule chain works for the devices of a device profile.

1. Open **Device profiles**, add a profile `Oven`, and choose `Oven line` as **Default rule chain**.
2. Add a device `Oven 1` with the profile `Oven`.

## 4. Send a value

Copy the access token of the device and send a value:

```bash
curl -X POST http://localhost:8080/api/v1/<access token>/telemetry \
  -H "Content-Type: application/json" -d '{"temperature": 22.5}'
```

Open the device: `temperature` is under **Latest telemetry**.

## 5. Watch a message

1. In the rule chain, open the **message type switch** and switch on debug for all messages, then save.
2. Send the value again.
3. Open the node again and look at **Events**, type **Debug**. You see the message coming in and going out, with its data, its metadata and the link it left on.

Debug of all messages stops by itself after a while. Debug of failures can stay on.

## What a message is

| Part | Holds |
|---|---|
| Data (`msg`) | What the device sent: `{"temperature": 22.5}` |
| Metadata (`metadata`) | Facts about it: `deviceName`, `deviceType`, `ts` |
| Type (`msgType`) | What it is: post telemetry, post attributes, an RPC request, an alarm, and more |

A node passes the message on over a link. The label of the link says which result it is for: **True** and **False** after a filter, **Success** and **Failure** after an action.

## Next

- [Check incoming values](/docs/user-guide/rule-engine-2-0/tutorials/validate-incoming-telemetry/)
- [Change values on the way](/docs/user-guide/rule-engine-2-0/tutorials/transform-telemetry/)
- [Raise and clear an alarm](/docs/user-guide/rule-engine-2-0/tutorials/create-clear-alarms/)
- [All nodes](/docs/user-guide/rule-engine-2-0/nodes/)
