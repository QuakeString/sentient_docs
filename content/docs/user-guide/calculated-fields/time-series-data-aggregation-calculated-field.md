+++
title = "Time series data aggregation"
description = "Hourly, daily, weekly or monthly figures from the history of an entity: energy per day, average per hour, running hours."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="5.2") }}

A **Time series data aggregation** field makes one figure per period from the history of the entity itself: the energy of each day, the average temperature of each hour, the number of starts per shift.

## Set it up

1. Add a calculated field of the type **Time series data aggregation**.
2. Under **Arguments**, add the keys to read, for example `power`.
3. Choose the **Interval**:

| Interval | Period |
|---|---|
| **Hour**, **Day**, **Month**, **Quarter**, **Year** | The calendar period |
| **Week (Mon - Sun)**, **Week (Sun - Sat)** | The week, starting on Monday or Sunday |
| **Custom** | A length you set |

An offset moves the start of the periods. With a daily interval and an offset of 6 hours, a day runs from 06:00 to 06:00, which fits a plant whose first shift starts at six.

4. Under **Metrics**, click **Add metric** for each figure:

| Setting | Meaning |
|---|---|
| **Metric name** | The key the figure is saved under, for example `powerAvgHour` |
| **Aggregation** | **Average**, **Minimum**, **Maximum**, **Sum**, **Count** or **Count unique** |
| **Value source** | **Key**: one argument. **Function**: an expression over the arguments |
| **Filter** | Optional. Only rows that fulfil it count, for example `power > 5` to count running time only |

## Examples

| Figure | Aggregation | Source |
|---|---|---|
| Average power per hour | Average | `power` |
| Peak current per day | Maximum | `current` |
| Parts per shift | Sum | `partsCount` |
| Readings while running | Count, with filter `power > 5` | `power` |

## Good to know

- After adding the field, use **Reprocess** to compute the past periods too.

## Related

- [Calculated fields](/docs/user-guide/calculated-fields/): arguments, output, reprocessing and debugging
