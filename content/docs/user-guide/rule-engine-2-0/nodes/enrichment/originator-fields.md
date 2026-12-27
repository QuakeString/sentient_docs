+++
title = "Originator fields"
description = "Adds message originator fields values into message or message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **originator fields** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds message originator fields values into message or message metadata.

Fetches fields values specified in the mapping. If specified field is not part of originator fields it will be ignored. Useful when you need to retrieve originator fields and use them for further message processing.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Originator fields mapping** |  | Target key fields support templatization. Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |
| **Add the values to** | `METADATA` |  |
| **Skip empty fields** | off | Fields with empty values will not be added to the output message/output metadata. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "dataMapping": {
    "name": "originatorName",
    "type": "originatorType"
  },
  "ignoreNullStrings": false,
  "fetchTo": "METADATA"
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
