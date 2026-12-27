+++
title = "Check incoming values"
description = "Drop values that cannot be right before they are saved, with a script filter in the rule chain."
aliases = ["/docs/tutorials/validate-incoming-telemetry/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A broken sensor sends 999 °C. If the value is saved, it spoils charts, averages and alarms. A filter in the rule chain drops it first.

## Before you start

Do the steps of [Your first rule chain](/docs/user-guide/rule-engine-2-0/re-getting-started/) once: there you make a rule chain of your own, link it to a device profile and send a value. The scripts on this page are written in Rhai. In each script node, choose **Rhai** as language.

## The rule chain

![The finished rule chain: message type switch, a script filter and save time series](/images/st/rule-chain-validate.webp)

**Input** → **message type switch** → (Post telemetry) → **script** filter → (True) → **save time series**

1. From **Filter**, add a **script** node between the switch and **save time series**. Name it `Plausible?`.
2. Its script:

```rhai
msg.temperature >= -40 && msg.temperature <= 125
```

3. Link the switch to the filter with **Post telemetry**, and the filter to **save time series** with **True**.

The script gives true or false. True goes on to be saved. False has no link, so the message ends there.

## Try it

| You send | Result |
|---|---|
| `{"temperature": 22.5}` | Saved |
| `{"temperature": 999}` | Dropped |
| `{"humidity": 40}` | Dropped too: there is no temperature to compare |

To let messages without a temperature pass:

```rhai
!("temperature" in msg) || (msg.temperature >= -40 && msg.temperature <= 125)
```

## See what was dropped

Link the filter with **False** to a **log** node, or to a **create alarm** node if somebody should look at the sensor. With debug on the filter you see each dropped message under **Events**.

## Good to know

- **Test script function** in the node runs the script on a sample message before you save.
