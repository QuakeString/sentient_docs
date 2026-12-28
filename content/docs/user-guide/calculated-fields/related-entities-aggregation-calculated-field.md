+++
title = "Related entities aggregation"
description = "Total, average, minimum or maximum over the related entities: the power of all machines of a line, the fullest tank of a site."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A **Related entities aggregation** field belongs to a parent, such as a line, and computes a figure from the latest values of its children: the total power of all machines of the line, the highest temperature in a hall, the number of machines that run.

It needs relations between the entities, for example the line **Contains** its machines. See [Relations](/docs/user-guide/entities-and-relations/).

## Set it up

1. Open the asset, or its asset profile, and add a calculated field of the type **Related entities aggregation**.
2. Under **Aggregation path: related entities**, say how to find the children: **Direction** and **Relation type**, for example down to child, `Contains`. **Add level** goes one step further, for example from a plant over its lines to their machines.
3. Under **Arguments**, add the keys to read from each child, for example `power`.
4. Under **Metrics**, click **Add metric**:

| Setting | Meaning |
|---|---|
| **Metric name** | The key the figure is saved under on the parent, for example `linePower` |
| **Aggregation** | **Average**, **Minimum**, **Maximum**, **Sum**, **Count** or **Count unique** |
| **Value source** | **Key**: one argument. **Function**: an expression over the arguments |
| **Filter** | Optional. Only children that fulfil it count, for example `power > 5` |

5. The **Deduplication interval** limits how often the figure is written when many children send at the same time.

## Examples

| On | Figure | Metric |
|---|---|---|
| Line | Total power | Sum of `power` |
| Line | Machines running | Count of `power` with filter `power > 5` |
| Hall | Highest temperature | Maximum of `temperature` |
| Tank farm | Total volume | Sum of `volume` |

## Good to know

- The figure follows the relations. A machine added to the line later is counted from its next value.
- For a total per hour or day, add a [time series data aggregation](/docs/user-guide/calculated-fields/time-series-data-aggregation-calculated-field/) of the result on the parent.

## Related

- [Calculated fields](/docs/user-guide/calculated-fields/): arguments, output, reprocessing and debugging
