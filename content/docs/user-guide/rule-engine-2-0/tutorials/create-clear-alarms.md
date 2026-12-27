+++
title = "Raise and clear an alarm"
description = "Raise an alarm when a value is too high and clear it when it is back to normal, with a rule chain."
aliases = ["/docs/tutorials/create-clear-alarms/", "/docs/user-guide/rule-engine-2-0/tutorials/create-clear-alarms-with-details/", "/docs/user-guide/rule-engine-2-0/tutorials/create-inactivity-alarm/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="4.1") }}

For most alarms you need no rule chain: set an **alarm rule** in the device profile, as the video shows. See [Alarm rules](/docs/user-guide/alarm-rules/). Use the rule chain when the condition needs a script, or data from somewhere else.

## Before you start

Do the steps of [Your first rule chain](/docs/user-guide/rule-engine-2-0/re-getting-started/) once: there you make a rule chain of your own, link it to a device profile and send a value. The scripts on this page are written in Rhai. In each script node, choose **Rhai** as language.

## The rule chain

![The finished rule chain: a script filter decides between create alarm and clear alarm](/images/st/rule-chain-alarm.webp)

**Input** → **message type switch** → (Post telemetry) → **save time series** → (Success) → **script** filter → (True) → **create alarm**, (False) → **clear alarm**

1. From **Filter**, add a **script** node `Too hot?`:

```rhai
msg.temperature > 80
```

2. From **Action**, add **create alarm**. Set **Alarm type** to `High temperature` and the severity to **Critical**.
3. From **Action**, add **clear alarm** with the same **Alarm type**, `High temperature`.
4. Link **save time series** to the filter with **Success**, the filter to **create alarm** with **True** and to **clear alarm** with **False**.

## Try it

| You send | Result |
|---|---|
| `{"temperature": 95}` | An alarm `High temperature`, critical, active, on the device |
| `{"temperature": 96}` | The same alarm stays; no second one is made |
| `{"temperature": 60}` | The alarm is cleared |

An alarm is known by its device and its type. That is why both nodes need the same type.

## What comes after

**create alarm** passes the message on over **Created** when the alarm is new, **Updated** when it was there already, and **False** when nothing was done. **clear alarm** uses **Cleared**. Link **Created** to what should happen once per alarm: an email, a message to another system, a command to the machine.

## Alarm details

Both nodes have a script that builds the details of the alarm, the extra facts shown with it. To keep the value that raised it:

```rhai
let details = #{};
details.temperature = msg.temperature;
details
```

## A device that stopped sending

A device that sends nothing sends no message either, so this rule chain cannot notice it. SENTIENT IIoT makes an inactivity event by itself after the device was silent for the inactivity time. In the **message type switch** it leaves on **Inactivity Event**; link that to **create alarm**, and **Activity Event** to **clear alarm**.
