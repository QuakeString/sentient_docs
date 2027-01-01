+++
title = "Data key settings"
description = "Label, colour, unit and decimals of a value, aggregation and delta over the time window, and a function that changes the value before it is shown."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A **data key** is one value that a widget shows: a time series key, an attribute, a field of the entity such as its name, or a field of an alarm. In the data of a widget, click the pencil of a key to open its **Data key configuration**.

![Data key configuration of a flow value: key, label, units, decimals, colour and post-processing](/images/st/widget-data-key.webp)

## General

| Setting | Does |
|---|---|
| **Key** | Which value. Its kind: **Time series**, **Attributes**, **Entity field**, **Alarm fields** |
| **Label** | The name shown in legends, table headers and tooltips. `${entityName}` and `${entityLabel}` put the entity into it |
| **Color** | Colour of the line, bar or slice |
| **Units** and **Decimals** | For this key, where they differ from the widget. See [Units and unit conversion](/docs/user-guide/ui/unit-conversion/) |

## Aggregation in a latest-values widget

A card or table that shows latest values can also show a figure over a time window:

| **Aggregation** | Shows |
|---|---|
| **None** | The latest value |
| **Min**, **Max** | Smallest or largest value in the time window |
| **Average** | The average |
| **Sum** | The sum of all values |
| **Count** | How many values arrived |

With an aggregation chosen, the widget gets a time window, for example *Current day*. Aggregated values are computed for fixed windows such as current hour, day or month.

**Enable delta calculation** compares the window with the one before. **Delta calculation result** is the **Previous value**, the **Delta (absolute)** or the **Delta (percent)**. *Energy today, and 8 % more than yesterday* is two keys on the same value.

## Post-processing

With **Use data post-processing function** you change each value before it is shown. The function gets

- `time`: timestamp of the current value;
- `value`: the current value;
- `prevValue`: result of the previous function call;
- `timePrev`: timestamp of the previous value;
- `prevOrigValue`: original previous value.

```javascript
// kilowatt from watt
return value / 1000;
```

```javascript
// change since the last value
return prevOrigValue !== undefined ? value - prevOrigValue : 0;
```

Use it for display only. A figure that reports, alarms or other dashboards need belongs in a [calculated field](/docs/user-guide/calculated-fields/), which is stored.

## Other settings

Many widgets add their own settings to a key on the **Advanced** tab: in a chart the kind of series and its axis, in a table the width of the column, its style and content.

A key of the kind **Function** produces test values with a **Data generation function**, to build a dashboard before the machine is there.

## Related

- [Working with widgets](/docs/user-guide/widgets/)
