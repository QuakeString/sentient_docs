+++
title = "Audit log"
description = "See who did what and when: sign-ins, changes to devices and dashboards, commands, alarms."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="8.4") }}

The **audit log** records what users do: who signed in, who changed a device, who sent a command, who acknowledged an alarm. Use it to find out what happened, and to show an auditor that changes are traceable.

## Open it

Open **Security**, **Audit logs** in the menu. A tenant administrator sees the whole tenant. On the page of a single entity or user, the tab **Audit logs** shows only what concerns it.

![The audit log: time, entity, user, action and status](/images/st/audit-logs.webp)

## What a line shows

| Column | Meaning |
|---|---|
| **Timestamp** | When |
| **Entity type**, **Entity name** | What was touched |
| **User** | Who did it |
| **Type** | What was done |
| **Status** | **Success** or **Failure** |
| **Details** | Opens the **Action data**: the content of the change, and for a failure the reason |

Choose the time window at the top, and search by name, user or type.

## What is recorded

| Group | Types |
|---|---|
| Sign-in | Login, Logout, Lockout |
| Entities | Added, Updated, Deleted, Assigned to Customer, Unassigned from Customer, Added to group, Removed from group |
| Data | Attributes updated, Attributes deleted, Attributes read, Telemetry read, Credentials read, Credentials updated |
| Commands | RPC call |
| Alarms | Alarm acknowledged, Alarm cleared, Alarm assigned, Alarm deleted, comments |
| Relations | Relation added, Relation updated, Relation deleted |
| Recipes | Created, updated, deleted, sent to the machine |
| Refused | Access denied |

## Good to know

- Values a device sends are not in the audit log; they are telemetry. The log is about what people and programs do through the web interface and the REST API.
- A program that works with an [API key](/docs/user-guide/security/api-keys/) is recorded under the user of the key.
