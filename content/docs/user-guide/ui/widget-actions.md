+++
title = "Widget actions"
description = "What happens when a user clicks in a widget: open another state or dashboard, a pop-up, a web address, or your own function."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="3.6") }}

An action connects a click to something that happens. With actions, a dashboard becomes an application: click a machine in a list, and its page opens.

## Add an action

1. Edit the widget and open **Actions**.
2. Click **Add action**.
3. Choose the **Action source** (where the user clicks), a **Name**, an icon, and the **Type** (what happens).
4. **Add**, then apply the widget and save the dashboard.

## Where the user clicks

Every widget has

- **Widget header button**: a button in the title bar of the widget;
- **On right click / long press**.

Other sources depend on the widget. A table has **Action cell button** (a button in each row), **On row click**, **On row double click** and **On cell click**. A map has the click on a marker, a polygon or a circle, and links in a tooltip. A Markdown/HTML card has **On HTML element click**. Buttons and many cards have their own **On click**, set in their appearance.

## What happens

| Type | Does |
|---|---|
| **Navigate to new dashboard state** | Opens another state of this dashboard. A back arrow leads back |
| **Update current dashboard state** | Stays on the state and changes its entity, for example to show another machine in the side layout |
| **Navigate to other dashboard** | Opens another dashboard, optionally a certain state of it, or **Open in a new browser tab** |
| **Open URL** | Opens a web address |
| **Custom action** | Runs your function |
| **Custom action (with HTML template)** | Runs your function with an own form or dialog that you write |
| **Mobile action** | Uses the phone: camera, QR code, position. See [Actions for the phone](/docs/mobile/mobile-actions/) |
| **Place map item** | On a map: lets the user set a marker, polygon or circle for an entity |
| **Do nothing** | For a button that is only there to be shown |

## Passing the machine along

With **Set entity from widget** on, the entity that was clicked (the row, the marker) goes into the dashboard state. An alias of the type **Entity from dashboard state** in the target state picks it up. See [Entity aliases](/docs/user-guide/ui/aliases/).

To carry more than one entity, give the parameter a name in **State entity parameter name** and use the same name in the alias.

## How the state is shown

**Dashboard state display option** for *Navigate to new dashboard state*:

| Option | Shows the state |
|---|---|
| **Normal** | In place of the current one |
| **Open in separate dialog** | In a dialog, with title, width and height that you set |
| **Open in popover** | In a small pop-up beside the click, with a preferred placement |

On a phone, **Open right dashboard layout (mobile view)** shows the side layout of the target state.

## Custom actions

The function gets `$event`, `widgetContext`, `entityId`, `entityName`, `additionalParams` and `entityLabel`. Through `widgetContext` you reach the services of the platform: read and write attributes, send a command to the device, open a state.

```javascript
// write a shared attribute of the clicked device
widgetContext.attributeService.saveEntityAttributes(entityId, 'SHARED_SCOPE',
  [{ key: 'setpoint', value: 72 }]).subscribe(() => {
    widgetContext.updateAliases();
  });
```

With an HTML template, the editor has tabs for the template, its CSS and the function, and the usual pattern is a dialog opened with `widgetContext.customDialog`.

A header button can have a show condition: a function that decides, from the data of the widget, whether the button is there.

## Related

- [Widget development](/docs/user-guide/contribution/widgets-development/)
