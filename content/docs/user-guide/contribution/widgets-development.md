+++
title = "Your own widgets"
description = "Write a widget in the widget editor: HTML, CSS and JavaScript that get live data from the platform."
aliases = ["docs/user-guide/contribution/widgets-development-before-3.0/", "/docs/user-guide/contribution/how-to-contribute-your-device-integration-guide/", "/docs/user-guide/contribution/how-to-contribute/", "/docs/user-guide/contribution/rule-node-development/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
When no widget of the library fits, write one. A widget is HTML, CSS and a piece of JavaScript; the platform gives it the data, the size and the settings.

Before you start, look at two shorter ways: the [Markdown/HTML card](/docs/user-guide/widgets/cards/markdown-html-card/) for content of your own, and a [SCADA symbol](/docs/dashboards/scada-editor/) for a drawing that lives.

## The widget editor

1. Open **Resources > Widgets library**, tab **Widgets**.
2. Click **+** and **Create new widget**, and choose the **Widget type**:

| Type | Gets |
|---|---|
| **Latest values** | The newest value of each key |
| **Time series** | The values of the time window |
| **Control widget** | A target device to send commands to |
| **Alarm widget** | Alarms |
| **Static widget** | No data |

The editor has the code on the left and a live preview on the right.

| Tab | Holds |
|---|---|
| **Resources** | Addresses of extra JavaScript and CSS files to load. **Is extension** marks a module built against the platform's types |
| **HTML** | The template |
| **CSS** | Styles; they apply only inside the widget |
| **Javascript** | The code |
| **Settings form** | The settings a dashboard user gets on the Appearance tab, as a list of fields |
| **Data key settings form**, **Latest data key settings form** | Settings per key |
| **Widget settings** | Title, description, default size, picture for the library |

**Run widget** (Ctrl+Enter) applies your changes to the preview. **Save widget** stores it; **Save widget as** makes a copy.

## The code

The code runs with `self` as the widget. You define functions that the platform calls:

| Function | Called |
|---|---|
| `self.onInit()` | Once, when the widget is ready. Build the content here |
| `self.onDataUpdated()` | When new data arrived |
| `self.onLatestDataUpdated()` | In a time series widget, when its latest keys changed |
| `self.onResize()` | When the size changed |
| `self.onEditModeChanged()` | When the dashboard goes into or out of edit mode |
| `self.onMobileModeChanged()` | When the dashboard changes between desktop and mobile view |
| `self.onDestroy()` | When the widget is removed. Stop timers and subscriptions here |
| `self.typeParameters()` | Returns limits, such as the largest number of data sources and keys |
| `self.actionSources()` | Returns the click sources your widget offers for actions |

Everything else comes through `self.ctx`. See [Widget API](/docs/user-guide/contribution/ui/basic-widget-api/).

## A latest values widget

HTML:

```html
<div class="box">
  <div class="name"></div>
  <div class="value"></div>
</div>
```

CSS:

```css
.box { height: 100%; display: flex; flex-direction: column;
       align-items: center; justify-content: center; }
.value { font-size: 40px; font-weight: 600; }
```

Javascript:

```javascript
self.onInit = function() {
  self.name = self.ctx.$container[0].querySelector('.name');
  self.value = self.ctx.$container[0].querySelector('.value');
  self.onDataUpdated();
};

self.onDataUpdated = function() {
  const series = self.ctx.data[0];
  if (!series || !series.data.length) { return; }
  const [ts, v] = series.data[series.data.length - 1];
  self.name.textContent = series.dataKey.label;
  self.value.textContent =
    self.ctx.utils.formatValue(v, self.ctx.decimals, self.ctx.units, true);
};

self.typeParameters = function() {
  return { maxDatasources: 1, maxDataKeys: 1 };
};
```

`self.ctx.data` has one entry per key and entity. Each has `datasource` (the entity), `dataKey` (name, label, colour, settings) and `data`, a list of `[timestamp, value]` pairs: one pair in a latest values widget, the whole time window in a time series widget.

## Settings

A field of the **Settings form** has an id, a name, a type (text, number, switch, colour, select and more) and a default. The dashboard user fills it in on the Appearance tab; your code reads it as `self.ctx.settings.<id>`.

## Good habits

- Take colours from the theme variables (`var(--tb-...)`) so the widget is right in light and dark.
- Never keep a value only in a variable that the template reads after a timer or a callback; write to the page yourself, or call `self.ctx.detectChanges()`.
- Free in `onDestroy` what you created.
- Keep the code small. Logic that reports or alarms also need belongs in a [calculated field](/docs/user-guide/calculated-fields/).

## Move a widget

Export a widget as a file from the library and import it on another server. A system administrator's widgets are there for every tenant.

## Related

- [Widget API](/docs/user-guide/contribution/ui/basic-widget-api/)
- [Widget library](/docs/user-guide/ui/widget-library/)
