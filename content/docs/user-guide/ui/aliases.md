+++
title = "Entity aliases"
description = "An alias tells a dashboard which devices and assets to show. Change the alias, and every widget that uses it follows."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="3.2") }}

A widget does not name its device directly. It names an **alias**, and the alias decides which entities that is. This is what lets one dashboard serve a hundred machines: the widgets stay as they are, the alias picks the machine.

## Add an alias

1. Open the dashboard and click **Edit**.
2. Click **Entity aliases** in the toolbar, then **Add alias**.
3. Give it an **Alias name** and choose the **Filter type**.
4. **Resolve as multiple entities** decides what a widget gets. On: all entities that match, for a table, a map or a chart with one line per machine. Off: the first one, for a widget that shows one machine.
5. **Add**, then **Save** the aliases and the dashboard.

![The Entity aliases dialog of a dashboard with two aliases](/images/st/dashboard-aliases.webp)

You can also create an alias while you set the data of a widget: type a new name in its **Entity alias** field.

## Filter types

| Filter type | Picks |
|---|---|
| **Single entity** | One entity that you choose |
| **Entity list** | Several entities of one type that you choose one by one |
| **Entity name** | Entities of one type whose name starts with a text |
| **Entity type** | All entities of a type, for example all devices |
| **Device type** / **Asset type** / **Entity View type** / **Edge type** | Entities with a profile or type, optionally with a name that starts with a text. *All boilers* is the device type `boiler` |
| **Entity from dashboard state** | The entity the user picked on the way here, for example by clicking a row. See [Widget actions](/docs/user-guide/ui/widget-actions/) |
| **Relations query** | Entities related to a root entity: everything that a line **Contains**, to a chosen depth |
| **Asset search query** / **Device search query** / **Entity view search query** / **Edge search query** | As the relations query, but only assets, devices, entity views or edges of the given types |
| **API Usage State** | The usage figures of the tenant |

For the relation queries, the **Root entity** can be a fixed one or, with **Use dashboard state entity as root**, the entity of the dashboard state. **Max relation level** limits the depth, and **Fetch last level relation only** returns only the entities at that depth.

## One dashboard for many machines

1. Make a list page: an alias *All machines* with **Device type**, shown in an entities table.
2. Make a detail state with an alias *Selected machine* of the type **Entity from dashboard state**. All widgets of the detail state use this alias.
3. On the table, add an action **On row click** that navigates to the detail state.

Clicking a row opens the detail state for that machine. A new machine of the same device type appears in the list by itself.

## Good to know

- A user sees only the entities the user may see. The same dashboard shows a customer only its own machines.
- If an alias finds nothing, its widgets say *No entities matching specified filter were found*.
- To narrow an alias by values, for example only machines that are running, add a **filter** to the widget's data source beside the alias.

## Related

- [Entities and relations](/docs/user-guide/entities-and-relations/)
- [Dashboards](/docs/user-guide/dashboards/)
