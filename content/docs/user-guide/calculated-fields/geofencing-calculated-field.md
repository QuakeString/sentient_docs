+++
title = "Geofencing calculated field"
description = "Know whether a vehicle or a mobile machine is inside a zone, and when it enters or leaves it."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A **Geofencing** field compares the GPS position of an entity with zones on the map: is the forklift in the loading bay, did the truck leave the site, has the mobile crane entered the restricted area.

## What you need

- An entity that sends its position as two time series, for example `latitude` and `longitude`.
- One or more zones. A zone is an entity, usually an asset, with its outline stored in an attribute. Draw the outline on a map widget, or store it as a list of coordinates.

## Set it up

1. Open the device, or its profile, and add a calculated field of the type **Geofencing**.
2. Under **Entity coordinates**, enter the **Latitude time-series key** and the **Longitude time-series key**.
3. Under **Geofencing zone groups**, click **Add zone group**:

| Setting | Meaning |
|---|---|
| **Name** | Name of the group, for example `allowed`. It becomes part of the output keys |
| **Target zone** | Where the zones are: one entity, or the entities related to this one |
| **Perimeter attribute key** | The attribute of the zone that holds its outline |
| **Report strategy** | **Presence status only**, **Transition events only**, or both |
| **Create relation with matched zones** | Makes a relation between the entity and the zone it is in, with the direction and relation type you set |

4. Add the field.

## What you get

For each zone group the entity gets, depending on the report strategy, its presence (inside or outside) and an event when it enters or leaves.

Use them in an [alarm rule](/docs/user-guide/alarm-rules/), for example an alarm when a vehicle is outside the allowed zone, or on a map widget to colour the marker.

## Good to know

- The zones of a group are read again at the refresh interval of the group, so a zone you move takes effect after that time.

## Related

- [Calculated fields](/docs/user-guide/calculated-fields/): arguments, output, reprocessing and debugging
