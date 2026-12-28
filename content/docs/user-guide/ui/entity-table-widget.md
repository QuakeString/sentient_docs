+++
title = "Entities table"
description = "A list of machines with their values, with search, sorting, coloured cells and a click that opens the machine."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The **Entities table** shows one row per entity of an alias and one column per data key. It is the usual start page of a dashboard: all machines with their state, and a click opens one.

## Add one

1. In edit mode click **Add widget**, open **Tables** and choose **Entities table**.
2. Choose an alias that resolves to multiple entities, for example all devices of a type. See [Entity aliases](/docs/user-guide/ui/aliases/).
3. Add the keys for the columns: time series, attributes and entity fields such as the name or the creation time.
4. **Add**.

![The settings of an entities table: an alias for all pumps and three columns with their labels](/images/st/widget-entities-table.webp)

## Table settings

| Setting | Does |
|---|---|
| **Entities table title** | The title |
| **Enable search** | Search field for the user |
| **Enable select columns to display** | Lets the user show and hide columns |
| **Always display header**, **Always display actions column** | Keep them visible while scrolling |
| **Display entity name column**, **Display entity label column**, **Display entity type column** | The fixed columns, each with its own title |
| **Display pagination**, **Default page size** | Pages instead of one long list |
| **Default sort order** | The key to sort by; a `-` before it sorts descending |
| **Row style** with **Use row style function** | Style a whole row from its values. The function gets `entity` and `ctx` |

## Column settings

Each key has its **Column settings**:

| Setting | Does |
|---|---|
| **Custom header title** | The column title |
| **Column width (px or %)** | Width |
| **Default column visibility** | **Visible**, **Hidden** or **Hidden in mobile mode** |
| **Cell style** with **Use cell style function** | Style a cell from its value |
| **Cell content** with **Use cell content function** | Show something else than the bare value |

A cell style function gets `value`, the `entity` (the whole row) and `ctx`, and returns CSS:

```javascript
if (value > 80) {
  return { color: '#fff', backgroundColor: '#d12730', fontWeight: 600 };
}
return {};
```

A cell content function returns text or HTML:

```javascript
return value ? 'Running' : 'Stopped';
```

## Actions

| Action source | The user |
|---|---|
| **On row click**, **On row double click** | Clicks a row |
| **On cell click** | Clicks a cell of a certain column |
| **Action cell button** | Clicks a button at the end of the row. Several buttons are possible, each with an icon and a show condition |
| **Widget header button** | Clicks a button in the title bar, for example *Add machine* |

The usual one: **On row click**, *Navigate to new dashboard state*, with **Set entity from widget**. See [Widget actions](/docs/user-guide/ui/widget-actions/).

## Related tables

The **Alarms table** lists alarms with acknowledge, clear and assign. The **Timeseries table** lists the history of values of one entity.
