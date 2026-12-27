+++
title = "GPS geofencing events"
description = "Generate GPS geofencing events."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **gps geofencing events** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Generate GPS geofencing events.

Generates events when GPS location enters or exits defined geofence areas.

## Outputs

The node sends the message on through one of these outputs:

- **Entered**
- **Left**
- **Inside**
- **Outside**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Latitude field name** | `latitude` |  |
| **Longitude field name** | `longitude` |  |
| **Perimeter type** | `POLYGON` |  |
| **Fetch perimeter information from metadata** | off | If perimeter type is set to 'Polygon' the value of metadata field '{{perimeterKeyName}}' will be set as perimeter definition without additional parsing of the value. Otherwise, if perimeter type is set to 'Circle' the value of '{{perimeterKeyName}}' metadata field will be parsed to extract 'latitude', 'longitude', 'radius', 'radiusUnit' fields that uses for circle perimeter definition. |
| **Perimeter key name** | `ss_perimeter` | Metadata field name that includes perimeter information. |
| **Center latitude** |  |  |
| **Center longitude** |  |  |
| **Range** |  |  |
| **Range units** | `METER` |  |
| **Polygon definition** | empty | Use the following format for manual definition of polygon: [[lat1,lon1],[lat2,lon2], ... ,[latN,lonN]]. |
| **Presence monitoring strategy** | on |  |
| **Minimal inside duration** | `1` |  |
| **Minimal inside duration time unit** | `MINUTES` |  |
| **Minimal outside duration** | `1` |  |
| **Minimal outside duration time unit** | `MINUTES` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "latitudeKeyName": "latitude",
  "longitudeKeyName": "longitude",
  "perimeterType": "POLYGON",
  "fetchPerimeterInfoFromMessageMetadata": false,
  "perimeterKeyName": "ss_perimeter",
  "rangeUnit": "METER",
  "polygonsDefinition": "",
  "reportPresenceStatusOnEachMessage": true,
  "minInsideDuration": 1,
  "minInsideDurationTimeUnit": "MINUTES",
  "minOutsideDuration": 1,
  "minOutsideDurationTimeUnit": "MINUTES"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
