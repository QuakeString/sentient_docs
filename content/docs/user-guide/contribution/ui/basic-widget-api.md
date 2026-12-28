+++
title = "Widget API"
description = "What a widget gets through self.ctx: data, settings, size, commands to the device, dashboard states, own subscriptions and the services of the platform."
aliases = ["/docs/user-guide/contribution/ui/advanced-development/", "/docs/user-guide/contribution/ui/custom-subscriptions/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The code of a widget reaches the platform through `self.ctx`. Custom actions get the same object as `widgetContext`. See [Your own widgets](/docs/user-guide/contribution/widgets-development/) for where the code goes.

## What is there

| Field | Is |
|---|---|
| `ctx.$container` | The element of the widget (jQuery). `ctx.$container[0]` is the DOM element |
| `ctx.width`, `ctx.height` | Size in pixels |
| `ctx.isEdit`, `ctx.isMobile`, `ctx.isPreview` | Edit mode, mobile view, preview in the editor |
| `ctx.settings` | Values of your settings form |
| `ctx.units`, `ctx.decimals` | Unit and decimals of the widget |
| `ctx.datasources` | The entities the widget reads from |
| `ctx.data` | The data: one entry per key and entity, each with `datasource`, `dataKey` and `data` (`[timestamp, value]` pairs) |
| `ctx.latestData` | In a time series widget, the latest keys |
| `ctx.timeWindow` | Start and end of the time window |
| `ctx.defaultSubscription` | The subscription that feeds `ctx.data` |
| `ctx.stateController` | The states of the dashboard |
| `ctx.actionsApi` | The actions the user set on the widget |
| `ctx.controlApi` | Commands to the target device (control widgets) |
| `ctx.subscriptionApi` | Own subscriptions |
| `ctx.utils` | `formatValue`, `getEntityDetailsPageURL` |

After you changed something the template shows, call `ctx.detectChanges()`.

## Format a value

```javascript
ctx.utils.formatValue(value, ctx.decimals, ctx.units, true);
```

`ctx.unitService` converts between units and gives the symbol of a unit for the unit system of the user.

## Commands to the device

In a control widget, the user chooses the target device. `ctx.controlApi` sends to it:

```javascript
ctx.controlApi.sendTwoWayCommand('getValue', {}, 5000).subscribe(
  (reply) => { show(reply); },
  (error) => { showError(ctx.defaultSubscription.rpcErrorText); }
);

ctx.controlApi.sendOneWayCommand('setValue', { on: true }, 5000).subscribe();
```

The arguments are the method, the parameters and the timeout in milliseconds; further ones make the command persistent with a number of retries. What a command is and how the device answers: [Commands to devices](/docs/user-guide/rpc/).

## Dashboard states

```javascript
// open a state for an entity
ctx.stateController.openState('details', {
  entityId: entityId, entityName: name
});

// change the entity of the current state
ctx.stateController.updateState(null, { entityId: entityId });

const params = ctx.stateController.getStateParams();
ctx.stateController.resetState();          // back to the first state
```

`stateController.stateChanged()` is an observable that tells you when the state changed.

## Actions set by the user

Declare the sources your widget offers, and run what the user set for them:

```javascript
self.actionSources = function() {
  return { tileClick: { name: 'Tile click', multiple: false } };
};

function onTileClick(event, entityId, entityName) {
  const found = ctx.actionsApi.getActionDescriptors('tileClick');
  if (found.length) {
    ctx.actionsApi.handleWidgetAction(event, found[0], entityId, entityName);
  }
}
```

`ctx.actionsApi.openDashboardStateInSeparateDialog(stateId, params, title, hideToolbar, width, height)` and `openDashboardStateInPopover(...)` open a state directly.

## Time window

```javascript
ctx.timewindowFunctions.onUpdateTimewindow(startMs, endMs);  // zoom in
ctx.timewindowFunctions.onResetTimewindow();                 // back
```

## Own subscriptions

A widget can read data it was not given in its settings, for example the keys of an entity the user clicked. Create a subscription, and remove it when you are done:

```javascript
const options = {
  type: 'latest',                        // or 'timeseries'
  datasources: [{
    type: 'entity',
    entityType: 'DEVICE',
    entityId: deviceId,
    dataKeys: [{ type: 'timeseries', name: 'temperature' },
               { type: 'attribute', name: 'serialNumber' }]
  }],
  callbacks: {
    onDataUpdated: (subscription) => {
      render(subscription.data);
    }
  }
};

ctx.subscriptionApi.createSubscription(options, true).subscribe(
  (subscription) => { self.extra = subscription; }
);

self.onDestroy = function() {
  if (self.extra) { ctx.subscriptionApi.removeSubscription(self.extra.id); }
};
```

For a time series subscription add `useDashboardTimewindow: false` and a `timeWindowConfig`, or leave both away to follow the dashboard. `self.useCustomDatasources = function() { return true; }` tells the editor that the widget needs no data source from the user.

The data arrives over the websocket as it changes; do not poll.

## Services of the platform

The context carries the services the platform's own pages use, among them `deviceService`, `assetService`, `attributeService`, `entityService`, `entityRelationService`, `dashboardService`, `userService`, `dialogs`, `customDialog`, `http`, `translate`, `date` and `router`.

```javascript
ctx.attributeService.saveEntityAttributes(entityId, 'SERVER_SCOPE',
  [{ key: 'note', value: text }]).subscribe(() => {
    ctx.showSuccessToast('Saved');
  });

ctx.dialogs.confirm('Stop the pump?', 'The line will stop.', 'Cancel', 'Stop')
  .subscribe((yes) => { if (yes) { stop(); } });
```

`ctx.http` calls the [REST API](/docs/reference/rest-api/) with the session of the user, so a widget can do what the user may do, and no more.

## Extensions

A larger widget is better built as a module with the platform's types (the package `sentient-ui-types`), compiled outside and loaded as a resource marked **Is extension**. It then has typed access to the same API and can bring Angular components of its own. The gateway pages of SENTIENT Gateway are built this way.
