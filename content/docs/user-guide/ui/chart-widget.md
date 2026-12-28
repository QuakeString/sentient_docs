+++
title = "Charts"
description = "Show history as lines, bars and points, compare with the period before, mark limits, and show shares as pie, doughnut and bars."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="3.3") }}

## Which chart

| You want to show | Use |
|---|---|
| How values changed over time | **Time series chart**: lines, bars or points over the time window |
| A value and its ranges over time | **Range chart**: the line is coloured by the range it is in |
| States over time: running, stopped, fault | **State chart** |
| Shares of a whole at this moment | **Pie**, **Doughnut**, **Polar area** |
| Values side by side at this moment | **Bars**, **Radar** |

## A time series chart

1. In edit mode click **Add widget**, open **Charts** and choose **Time series chart**. **Line chart**, **Bar chart** and **Point chart** are in the same bundle.
2. Choose the device or the alias, and the keys. Each key becomes a series.
3. **Add**. Set the time window in the header of the widget or use the one of the dashboard.

![The settings of a time series chart in Basic mode: time window, data source, series and Y axes](/images/st/widget-chart-basic.webp)

### Series

In the settings of a key:

| Setting | Does |
|---|---|
| **Type** | **Line** or **Bar** |
| **Line type**, **Line width**, point shape | How the line looks |
| Y axis | Which axis the series uses |
| **Show in legend**, **Hidden by default** | A series can be there but off until the user clicks it in the legend |

### Axes

A chart can have several **Y axes**, left and right, each with its label, unit and range. Put values of a different size, such as temperature and pressure, on different axes.

### Thresholds

A **threshold** is a horizontal line at a limit. Its value is a **Constant**, a **latest key** of the same entity, or a key of another **entity**. A limit that is stored as an attribute moves with it.

### More

- **Data zoom**: zoom with the mouse wheel and a bar below the chart.
- **Stack mode**: series are put on top of each other.
- **Comparison**: shows the same series of an earlier period (the previous interval, a day, week, month or year ago, or a custom interval), in its own colour and on its own X axis.
- **States** (state chart): give values names, such as 0 = Stopped, 1 = Running.
- Bars of data that is not aggregated: **Bar width strategy for non-aggregated data** groups or separates them.

## Time window and aggregation

A chart draws what the time window gives it. For a long window, choose an aggregation (average, min, max, sum, count) and a grouping interval, so that a month is drawn as hourly averages and not as millions of points. See [Dashboards](/docs/user-guide/dashboards/).

## Good to know

- A chart updates live as values arrive.
- The legend can show the min, max, average and total value per series.
- **Enable data export** in the widget card settings lets users download the data shown as CSV, XLS, XLSX or ODS.

## Related

- [Data key settings](/docs/user-guide/ui/advanced-data-key-configuration/)
- [Industrial equipment widgets](/docs/dashboards/industrial-widgets/)
