+++
title = "ODBC connector"
description = "Read rows from a SQL database with SENTIENT Gateway over ODBC and store them as telemetry."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **ODBC** connector reads a SQL database again and again and turns new rows into telemetry and attributes. Use it for a machine or an older system that writes its values into a database. It can also call stored procedures from a dashboard.

## What you need

- The gateway's Docker image. It contains the ODBC driver manager and the drivers for PostgreSQL, MariaDB/MySQL and SQLite. For another database, mount an `/etc/odbcinst.ini` that registers its driver.
- A database user that may only read the tables you need.
- A column that grows with every new row, such as a time or a running number.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **ODBC** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "connection": {
    "str": "Driver={PostgreSQL};Server=192.168.1.70;Port=5432;Database=plant;Uid=<user>;Pwd=<password>;",
    "attributes": { "autocommit": true, "timeout": 0 },
    "reconnect": true,
    "reconnectPeriod": 60
  },
  "polling": {
    "query": "SELECT ts, line, temperature, pressure FROM readings WHERE ts > ? ORDER BY ts ASC LIMIT 100",
    "period": 10,
    "iterator": {
      "column": "ts",
      "query": "SELECT MIN(ts) - 1 FROM readings",
      "persistent": true
    }
  },
  "mapping": {
    "device": { "type": "Line", "name": "'Line ' + line" },
    "attributes": [],
    "timeseries": [
      { "name": "temperature", "value": "temperature" },
      { "name": "pressure", "value": "pressure" }
    ]
  },
  "serverSideRpc": {
    "enableUnknownRpc": false,
    "methods": [ { "name": "resetCounter", "args": [ 1 ] } ]
  }
}
```

## Settings

| Setting | Meaning |
|---|---|
| `connection.str` | The ODBC connection string of the database |
| `reconnect`, `reconnectPeriod` | Connect again after a break, and the pause in seconds |
| `polling.query` | The query that fetches new rows. The `?` is filled with the last value of the iterator column |
| `polling.period` | Seconds between two queries |
| `iterator.column` | The growing column that marks how far the gateway has read |
| `iterator.query` | Where to start the first time |
| `iterator.persistent` | `true`: the position survives a restart of the gateway |
| `mapping.device` | Device name and device profile. Each is an expression over the columns of the row |
| `mapping.timeseries`, `mapping.attributes` | Key name and an expression over the row. `"*"` takes every column |
| `serverSideRpc.methods` | Stored procedures a dashboard may call, with fixed arguments if needed |

## When something is wrong

| What you see | What to do |
|---|---|
| The connector is refused at start | The gateway is a bare binary for a small device, which has no ODBC. Use the Docker image |
| The driver is not found | The name in `Driver={...}` must be one registered in `odbcinst.ini` |
| The same rows again and again | The query does not filter by the iterator column with `?`, or does not sort by it |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
