+++
title = "GPS geofencing filter"
description = "Filter messages based on GPS coordinates."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **gps geofencing filter** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Filter messages based on GPS coordinates.

Checks if GPS location is within defined perimeter.

## Outputs

The node sends the message on through one of these outputs:

- **True**
- **False**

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
  "polygonsDefinition": ""
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
