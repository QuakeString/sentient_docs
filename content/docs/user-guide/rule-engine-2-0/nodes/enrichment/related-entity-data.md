+++
title = "Related entity data"
description = "Adds originators related entity attributes or latest telemetry or fields into message or message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **related entity data** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds originators related entity attributes or latest telemetry or fields into message or message metadata.

Related entity lookup based on the configured relation query. If multiple related entities are found, only first entity is used for message enrichment, other entities are discarded. Useful when you need to retrieve data from an entity that has a relation to the message originator and use them for further message processing.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Relations query** |  |  |
| **Data to fetch** | `ATTRIBUTES` |  |
| **Latest telemetry mapping** |  | All input fields support templatization. Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |
| **Fields mapping** |  | If the message field is set to $entityId, the message originator's id will be saved to the specified table column. |
| **Add the values to** | `METADATA` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "dataMapping": {
    "serialNumber": "sn"
  },
  "dataToFetch": "ATTRIBUTES",
  "fetchTo": "METADATA",
  "relationsQuery": {
    "direction": "FROM",
    "maxLevel": 1,
    "filters": [
      {
        "relationType": "Contains",
        "entityTypes": []
      }
    ]
  }
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
