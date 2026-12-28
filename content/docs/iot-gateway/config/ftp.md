+++
title = "FTP connector"
description = "Read measurement files from an FTP server with SENTIENT Gateway and turn their lines into telemetry."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
Some machines and loggers write their values to files on an FTP server. The **FTP** connector reads these files again and again, turns their lines into telemetry and attributes, and can write files back.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **FTP** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

A logger writes CSV files. The first line holds the column names `time,temperature,pressure`, each further line one reading:

```json
{
  "host": "192.168.1.60",
  "port": 21,
  "TLSSupport": false,
  "security": { "type": "basic", "username": "<user>", "password": "<password>" },
  "paths": [
    {
      "devicePatternName": "Kiln logger",
      "devicePatternType": "Logger",
      "path": "data/*.csv",
      "delimiter": ",",
      "readMode": "PARTIAL",
      "maxFileSize": 5,
      "pollPeriod": 60,
      "withSortingFiles": true,
      "timeseries": [
        { "type": "double", "key": "temperature", "value": "${temperature}" },
        { "type": "double", "key": "pressure", "value": "${pressure}" }
      ],
      "attributes": []
    }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `host`, `port` | Address of the FTP server |
| `TLSSupport` | `true` for FTP over TLS. The certificate of the server is checked; for a private certificate authority name it in `caCert` |
| `security` | `anonymous`, or `basic` with user name and password |
| `path` | The files to read. `*` stands for any text in a folder or file name |
| `devicePatternName`, `devicePatternType` | Device name and device profile in SENTIENT IIoT |
| `delimiter` | The character between the columns |
| `readMode` | `FULL` reads the whole file each time, `PARTIAL` only the new lines |
| `maxFileSize` | Larger files, in megabytes, are skipped |
| `pollPeriod` | Seconds between two reads |
| File type | `.csv` files are read as a table: the first line holds the column names, and a value is `${column name}`. `.json` files are read with paths, `${a.b}`. A `.txt` file is read as a table too, or with `txtFileDataView` set to `SLICED` by position in the line, `[0:4]` |
| `timeseries`, `attributes` | The values, with `type`, `key` and `value` |
| `attributeUpdates` | Write a changed shared attribute into a file: `path`, `deviceNameFilter`, `writingMode` and `valueExpression` |
| `serverSideRpc` | Let a dashboard read or write a file |

## When something is wrong

| What you see | What to do |
|---|---|
| Login fails | User name, password, and whether the server asks for TLS |
| Connects, no values | The path matches no file, or the delimiter is wrong |
| The same values again and again | Use `readMode` `PARTIAL` |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
