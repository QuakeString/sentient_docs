+++
title = "Maps"
description = "Show machines, vehicles and areas on a map or on a picture of your plant, with markers, polygons, circles and trips."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A map widget places entities by their position. The position comes from the values of the entity: latitude and longitude on a map of the world, or X and Y on a picture.

## Map or picture

**Map type**:

| Type | Is |
|---|---|
| **Map** | A map of the world. **Map layers** are the backgrounds the user can switch between: **Roadmap**, **Satellite**, **Hybrid**, from a map provider or from your own tile address |
| **Image** | A picture of your own, for example the floor plan of the plant. Positions are X and Y between 0 and 1 from the top left corner. The picture can be fixed or come from an attribute of an entity |

A map provider on the internet needs the internet, and some need a key of your own. A closed network uses the image map or its own tile server.

![The settings of a map: three map layers, and a marker overlay that takes latitude and longitude from the machines](/images/st/widget-map.webp)

## What is drawn

**Overlays** are the things on the map. Each has its own data source (alias and filter), keys and appearance.

| Overlay | Draws | Needs |
|---|---|---|
| **Markers** | A point per entity, as a **Shape**, an **Icon** or an **Image** | A **latitude key** and a **longitude key** (or X and Y) |
| **Polygons** | An area per entity: a zone, a field, a hall | A **polygon key** that holds the corners |
| **Circles** | A circle per entity | A **circle key** that holds centre and radius |
| **Trips** | The way an entity took over the time window, with a marker that can be played along it | History of latitude and longitude |

For each overlay:

- **Color**: **Constant**, by **Range** of a key, or by a **Function**. A marker turns red when its machine is in alarm.
- **Label**: text beside the item, as a pattern such as `${entityName}` or a function.
- **Tooltip**: what shows on click or hover, as a pattern with values (`${temperature:1} °C`) or a function. A tooltip can hold links that run actions.
- **On click**: the action when the user clicks the item, for example open the page of the machine.
- **Groups**: names with which the user can switch sets of items on and off.

Markers can be clustered: many markers close together are shown as one with a count until the user zooms in.

## Let users place things

With the **Instruments** of an overlay switched on, users can add, move and remove items on the map: drag a marker to where the machine stands, draw the outline of a zone. The map writes the position to an attribute of the entity; **Scope of the attribute to persist location** sets which kind.

The widget action **Place map item** starts this from a button: the user picks an entity and clicks its place.

## Map settings

| Setting | Does |
|---|---|
| **Map controls** | Position of the buttons; zoom by **Scroll**, **Double click** and **Control buttons** |
| **Scale** | A scale bar, **Metric** or **Imperial** |
| **Fit map bounds to cover all markers** | Zooms so that everything is in view |
| **Default map center position**, **Default map zoom level** | The view when nothing is to be fitted |
| **Limit of entities to load** | Upper limit per data source |

## Zones and alarms

A polygon or circle on the map is a picture. To be told when a vehicle leaves a zone, use a [geofencing calculated field](/docs/user-guide/calculated-fields/geofencing-calculated-field/) or the GPS geofencing rule nodes; they can use the same zone attribute.

## Related

- [Widget actions](/docs/user-guide/ui/widget-actions/)
- [Entity aliases](/docs/user-guide/ui/aliases/)
