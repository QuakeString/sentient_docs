+++
title = "SCADA symbol scripts"
description = "The functions of a SCADA symbol: read values, change parts of the drawing, animate, and send an action on a click."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A SCADA symbol is an SVG drawing with scripts that change it from the data. This page is the reference for those scripts. How to open the editor, tag parts and define behaviors and properties is on [SCADA symbol editor](/docs/dashboards/scada-editor/).

## Where scripts go

| Script | Runs | Gets |
|---|---|---|
| **State render function** of the symbol (General tab) | On every change of a value or property | `ctx`, `svg` |
| State render function of a **tag** | On every change, once for each element with this tag | `ctx`, `element` |
| **On click action**, **On press action**, **On release action** of a tag | When the user clicks, presses or releases the element | `ctx`, `element`, `event` |

`element` and `svg` are SVG.js objects: `element.attr({...})`, `element.fill(colour)`, `element.stroke(...)`, `element.show()`, `element.hide()`, `element.transform({...})`.

## The context

| Field | Holds |
|---|---|
| `ctx.values` | The current value of each behavior of the type **Value**, by its id: `ctx.values.running` |
| `ctx.properties` | The properties the dashboard user set, by id: `ctx.properties.runningColor` |
| `ctx.tags` | The elements of each tag, by tag name: `ctx.tags.rotor` is a list |
| `ctx.svg` | The whole drawing |
| `ctx.api` | The functions below |

## Functions

| Function | Does |
|---|---|
| `ctx.api.text(element, text)` | Sets the text of an element |
| `ctx.api.font(element, font, color)` | Sets font and colour from a font property |
| `ctx.api.icon(element, icon, size, color, center)` | Shows an icon in an element |
| `ctx.api.formatValue(value, decimals, units, showZeroDecimals)` | Formats a number |
| `ctx.api.unitSymbol(unit)`, `ctx.api.convertUnitValue(value, unit)` | Symbol and converted value for the unit system of the user |
| `ctx.api.resolveColor(value)` | Gives the colour for the current theme when a property holds a light and a dark colour |
| `ctx.api.enable(element)`, `ctx.api.disable(element)` | Makes an element clickable or not, with the look of it |
| `ctx.api.cssAnimate(element, duration)` | Starts an animation of an element and returns it; `ctx.api.cssAnimation(element)` gives the running one |
| `ctx.api.resetCssAnimation(element)`, `ctx.api.finishCssAnimation(element)` | Stops an animation, back at the start or at the end |
| `ctx.api.connectorAnimate(element, path, reversedPath)` | Flow animation along a pipe or line; `resetConnectorAnimation`, `finishConnectorAnimation` stop it |
| `ctx.api.callAction(event, behaviorId, value, observer)` | Runs a behavior of the type **Action** or **Widget action** |
| `ctx.api.setValue(valueId, value)` | Sets a value locally, so the drawing responds at once while the command is on its way |
| `ctx.api.operate(event, operations)` | Switchgear: offers the operations in the operate dialog with confirmation |
| `ctx.api.symbolScale()` | Current scale of the symbol, to keep line widths in proportion |
| `ctx.api.generateElementId()` | A unique id, for gradients and clip paths you create |

## Examples

Colour a part by state (state render function of the tag `body`):

```javascript
const colour = ctx.values.fault ? ctx.properties.faultColor
  : ctx.values.running ? ctx.properties.runningColor
  : ctx.properties.stoppedColor;
element.attr({ fill: ctx.api.resolveColor(colour) });
```

Turn a rotor while the motor runs (tag `rotor`):

```javascript
let animation = ctx.api.cssAnimation(element);
if (ctx.values.running) {
  if (!animation) {
    animation = ctx.api.cssAnimate(element, 2000)
      .rotate(360).loop();
  } else {
    animation.play();
  }
} else if (animation) {
  animation.pause();
}
```

Show a value (tag `value`):

```javascript
ctx.api.text(element, ctx.api.formatValue(ctx.values.level, 1, '%'));
```

Start on a click (on click action of the tag `startButton`); the drawing switches at once and falls back if the command fails:

```javascript
ctx.api.setValue('running', true);
ctx.api.callAction(event, 'start', undefined, {
  error: () => { ctx.api.setValue('running', false); }
});
```

## Good to know

- A render function runs often. Read values, set attributes, and leave. Create elements once and reuse them.
- Do not start a new animation on every run; ask for the running one first.
- A symbol that sends commands should respect **Block writes while offline** of the device state settings; `callAction` does so by itself.
- Open a built-in symbol (**Include system symbols**) to see how the pumps, valves and breakers are made.

## Related

- [SCADA](/docs/user-guide/scada/)
- [SCADA symbol editor](/docs/dashboards/scada-editor/)
