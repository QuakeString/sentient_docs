+++
title = "Markdown/HTML card"
description = "A card whose content you write yourself, as Markdown or HTML with live values in it."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The **Markdown/HTML Card** shows text that you write, with values of the entity in it. Use it for what no ready widget shows: a nameplate, a hint for the operator, a small table of your own.

## Add one

1. In edit mode click **Add widget**, open **Cards** and choose **Markdown/HTML Card**.
2. Choose the device or alias and the keys you want to show.
3. Open **Appearance** and write the **Markdown/HTML pattern**.
4. **Add**.

![The Appearance tab of a Markdown/HTML card with a pattern that shows the name and the flow of a pump](/images/st/widget-markdown.webp)

## The pattern

Write Markdown or HTML. A variable in `${...}` is replaced by the value:

```markdown
### ${entityName}

| | |
|---|---|
| Temperature | **${temperature:1} °C** |
| Pressure | **${pressure:2} bar** |
| Serial number | ${serialNumber} |
```

- `${temperature}` is the value of the key with this label.
- `${temperature:1}` shows it with one decimal.
- `${entityName}` and `${entityLabel}` are the name and the label of the entity.

## A function instead of a pattern

With **Use markdown/HTML value function**, a function returns the text. It gets `data`, a list with one object per entity that holds its keys, and `ctx`.

```javascript
const d = data[0] || {};
const state = d.running ? 'Running' : 'Stopped';
const colour = d.running ? '#198038' : '#d12730';
return `<div class="state" style="color:${colour}">${state}</div>
<div class="since">since ${ctx.date.transform(d.stateSince, 'HH:mm')}</div>`;
```

With an alias that resolves to several entities, loop over `data` to make one block per entity.

## Style

**Markdown/HTML CSS** takes your own CSS for the card. **Apply default markdown style** gives headings, tables and lists the usual look; switch it off when your HTML brings its own.

Use the colours of the theme (`var(--tb-...)` variables) or neutral ones, so that the card is readable in light and dark.

## Clicks

Give an element an `id`. Under **Actions**, add an action with the source **On HTML element click** and the id as its **Name**: a click on the element runs it. See [Widget actions](/docs/user-guide/ui/widget-actions/).

## Good to know

- The card updates when a value changes.
- Scripts inside the HTML are not run. For logic use the value function, for interaction an action.
