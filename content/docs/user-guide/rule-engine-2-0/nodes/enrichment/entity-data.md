+++
title = "Entity data"
description = "Fetch entity data."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **entity data** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Fetch entity data.

Fetches entity data (attributes, telemetry, fields) using complex queries with filtering, sorting, and pagination support.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "entityFilter": {
    "type": "singleEntity",
    "entityId": ""
  },
  "fetchKeys": {
    "attribute_kv": [
      {
        "scope": "SERVER_SCOPE",
        "keys": []
      }
    ],
    "telemetry": [],
    "entityFields": true
  },
  "destination": "MESSAGE_DATA",
  "limit": 100
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
