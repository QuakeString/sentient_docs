+++
title = "Change values on the way"
description = "Convert units and add computed values to a message with a script transformation node."
aliases = ["/docs/user-guide/rule-engine-2-0/tutorials/transform-telemetry-using-previous-record/", "/docs/tutorials/telemetry-delta-calculation/", "/docs/user-guide/rule-engine-2-0/tutorials/telemetry-delta-validation/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A device sends what it measures. Often you want something else saved: another unit, a computed value, a clearer name. A **script** transformation node changes the message before it is saved.

For values computed from saved data, such as averages, totals and differences over time, use [calculated fields](/docs/user-guide/calculated-fields/). They need no rule chain.

## Before you start

Do the steps of [Your first rule chain](/docs/user-guide/rule-engine-2-0/re-getting-started/) once: there you make a rule chain of your own, link it to a device profile and send a value. The scripts on this page are written in Rhai. In each script node, choose **Rhai** as language.

## The rule chain

**Input** → **message type switch** → (Post telemetry) → **script** transformation → (Success) → **save time series**

1. From **Transformation**, add a **script** node. Name it `Add Fahrenheit`.
2. Its script:

```rhai
msg.temperatureF = msg.temperature * 1.8 + 32;
#{msg: msg, metadata: metadata, msgType: msgType}
```

3. Link the switch to it with **Post telemetry**, and it to **save time series** with **Success**.

The last line is what the node passes on: the data, the metadata and the type of the message.

## Try it

Send `{"temperature": 20}`. The device then has two keys: `temperature` 20 and `temperatureF` 68.

## More examples

Rename a key and drop the old one:

```rhai
msg.bearingTemperature = msg.t1;
msg.remove("t1");
#{msg: msg, metadata: metadata, msgType: msgType}
```

Scale a raw value of 4 to 20 mA to 0 to 10 bar:

```rhai
msg.pressure = (msg.raw - 4.0) / 16.0 * 10.0;
#{msg: msg, metadata: metadata, msgType: msgType}
```

Pass on only some values:

```rhai
#{msg: #{temperature: msg.temperature}, metadata: metadata, msgType: msgType}
```

## Good to know

- If the script fails, for example because a key is missing, the message leaves on **Failure**. Link that to a **log** node while you test.
- A whole number divided by a whole number stays whole. Write `16.0`, not `16`, when you want decimals.
