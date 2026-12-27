+++
title = "Create alarm"
description = "Create or update alarm."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **create alarm** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Create or update alarm.

Creates new alarm or updates existing alarm for the originator entity.

## Outputs

The node sends the message on through one of these outputs:

- **Created**
- **Updated**
- **False**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Use message alarm data** | off |  |
| **Overwrite alarm details** | off |  |
| **Script language** | `RHAI` |  |
| **Alarm details function (JavaScript)** | see below |  |
| **Alarm details function (Rhai)** | see below |  |
| **Alarm type** | `General Alarm` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Use alarm severity pattern** | off |  |
| **Alarm severity** | `CRITICAL` |  |
| **Propagate alarm to related entities** | off |  |
| **Propagate alarm to entity owner (Customer or Tenant)** | off |  |
| **Propagate alarm to Tenant** | off |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "scriptLang": "RHAI",
  "alarmDetailsBuildJs": "var details = {};\nif (metadata.prevAlarmDetails) {\n    details = JSON.parse(metadata.prevAlarmDetails);\n    //remove prevAlarmDetails from metadata\n    delete metadata.prevAlarmDetails;\n    //now metadata is the same as it comes IN this rule node\n}\n\n\nreturn details;",
  "alarmDetailsBuildRhai": "let details = #{};\nif \"prevAlarmDetails\" in metadata {\n    details = parse_json(metadata[\"prevAlarmDetails\"]);\n    metadata.remove(\"prevAlarmDetails\");\n}\ndetails",
  "alarmType": "General Alarm",
  "severity": "CRITICAL",
  "propagate": false,
  "propagateToOwner": false,
  "propagateToTenant": false,
  "useMessageAlarmData": false,
  "overwriteAlarmDetails": false,
  "dynamicSeverity": false,
  "relationTypes": []
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
