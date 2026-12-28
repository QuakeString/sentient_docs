+++
title = "Working with widgets"
description = "Add a widget to a dashboard, give it data, and set how it looks and what it does."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A dashboard is made of **widgets**. Each one shows or does one thing: a value, a chart, a table, a switch, a map.

## Kinds of widget

| Kind | Shows or does | Examples |
|---|---|---|
| **Latest values** | The newest value of keys | Cards, gauges, entities table, level indicators |
| **Time series** | Values over the time window | Charts, timeseries table |
| **Control widget** | Sends a command or writes a value | Switches, buttons, sliders, inputs |
| **Alarm widget** | Alarms | Alarms table, alarm count |
| **Static widget** | Something that needs no data | Text, picture, navigation |

The widgets come in bundles: charts, cards, gauges, tables, maps, buttons, [industrial equipment](/docs/dashboards/industrial-widgets/), [SCADA symbols](/docs/user-guide/scada/) and more. See the [Widget library](/docs/user-guide/ui/widget-library/).

## Add a widget

1. Open the dashboard and click **Edit**.
2. Click **Add widget**. Search by name, or open a bundle.
3. Choose the widget. Its settings open.
4. Give it data (below), then **Add**.
5. Drag it to its place, drag a corner to size it, and **Save** the dashboard.

## Give it data

A widget reads from a **device** that you choose directly, or from an **entity alias** that can stand for one or many entities (see [Entity aliases](/docs/user-guide/ui/aliases/)). Then you choose the **data keys**: type the first letters, and the keys that the entity has are offered.

A **filter** narrows the entities of an alias by their values. A **Function** data source makes test values.

Widgets that use history have a **time window**: their own, or the one of the dashboard.

## The settings

Many widgets open in **Basic** mode with the settings most people need. **Advanced** shows all of them, in tabs:

| Tab | Sets |
|---|---|
| **Data** | Data source, keys, filter, time window |
| **Appearance** | What this kind of widget offers: colours, ranges, layout of the value, legend |
| **Widget card** | Title, icon, background, border, padding, shadow, **Enable fullscreen**, **Enable data export** |
| **Actions** | What clicks do. See [Widget actions](/docs/user-guide/ui/widget-actions/) |
| **Layout** | Resizing, **Preserve aspect ratio**, and for the phone the order, the height and **Hide widget in mobile mode** |

The **Data** tab of a chart with two data sources:

![The Data tab of a chart: time window and two data sources, each with an entity alias and its time series data keys](/images/st/widget-chart-data.webp)

**Appearance** holds what this kind of widget offers. For a chart that is units, comparison, axes and thresholds:

![The Appearance tab of a chart: units, decimals, comparison, Y axes and thresholds](/images/st/widget-chart-appearance.webp)

**Widget card** is the same for most widgets:

![The Widget card tab: title, icon, text and background colour, padding and margin](/images/st/widget-chart-card.webp)

![The Layout tab: resize options, and the settings for mobile](/images/st/widget-chart-layout.webp)

**Preview** shows the widget with your changes. **Apply** takes them over, **Decline** drops them; the dashboard still has to be saved.

Units and decimals are set for the widget and can differ per key. See [Data key settings](/docs/user-guide/ui/advanced-data-key-configuration/).

## Work with widgets on the dashboard

In edit mode, the menu of a widget (right click) offers **Edit**, **Copy**, **Copy reference**, **Remove** and export. A copied widget is pasted with a right click on an empty place (**Paste**), also on another dashboard.

**Copy reference** and **Paste reference** put the same widget in a second place, for example in another state: a change to one changes the other.

Export saves one widget with its settings as a file; **Import widget** in the add menu loads it.

## Colours by value

Most value settings take a colour that depends on the value: **Constant**, **Range** (below 20 blue, above 80 red), **Gradient**, or a **Function**. A widget that follows the light and dark theme takes its default colours from the theme.

## Related

- [Dashboards](/docs/user-guide/dashboards/)
- [Charts](/docs/user-guide/ui/chart-widget/), [Maps](/docs/user-guide/widgets/map-widgets/), [Entities table](/docs/user-guide/ui/entity-table-widget/), [Markdown/HTML card](/docs/user-guide/widgets/cards/markdown-html-card/)
- [Your own widgets](/docs/user-guide/contribution/widgets-development/)
