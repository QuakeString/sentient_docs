+++
title = "Database query"
description = "Query an external PostgreSQL database."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **database query** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Query an external PostgreSQL database.

Runs SQL against an external PostgreSQL database (never the platform's own). Use $1, $2, ... placeholders; 'parameters' holds ${key} templates resolved from message data, then metadata, and always bound as parameters. Read-only unless readOnly is false. Rows go to resultKey as a JSON array.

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
  "query": "SELECT * FROM my_table WHERE id = $1",
  "parameters": [
    "${id}"
  ],
  "dataSource": {
    "type": "postgresql",
    "host": "",
    "port": 5432,
    "database": "",
    "username": "",
    "password": "",
    "sslMode": "prefer"
  },
  "resultKey": "queryResult",
  "destination": "DATA",
  "maxRows": 100,
  "timeoutMs": 5000,
  "readOnly": true
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
