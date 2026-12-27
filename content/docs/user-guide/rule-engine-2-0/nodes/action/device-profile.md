+++
title = "Device profile"
description = "Process device messages based on device profile settings."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **device profile** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Process device messages based on device profile settings.

Create and clear alarms based on alarm rules defined in device profile. The output relation type is either 'Alarm Created', 'Alarm Updated', 'Alarm Severity Updated' and 'Alarm Cleared' or simply 'Success' if no alarms were affected.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**
- **Alarm Created**
- **Alarm Updated**
- **Alarm Severity Updated**
- **Alarm Cleared**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Persist state of alarm rules** | off | If enabled, the rule node will store the state of processing to the database. |
| **Fetch state of alarm rules** |  | If enabled, the rule node will restore the state of processing on initialization and ensure that alarms are raised even after server restarts. Otherwise, the state will be restored when the first message from the device arrives. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "persistAlarmRulesState": false,
  "fetchToData": false
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
