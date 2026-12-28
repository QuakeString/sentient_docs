+++
title = "Templates in rule nodes"
description = "Put values of the message into the settings of a rule node with ${...} and $[...]."
aliases = ["/docs/user-guide/ui/templatization"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Many settings of rule nodes accept a **template**: a text in which a placeholder is replaced by a value of the message that is passing. That way one node serves every device.

## The two placeholders

| Write | It is replaced by |
|---|---|
| `${name}` | the value of `name` in the **metadata** of the message |
| `$[name]` | the value of `name` in the **data** of the message |

A message from a device named Oven 1 with the data `{"temperature": 95}`:

| Template | Result |
|---|---|
| `High temperature on ${deviceName}` | `High temperature on Oven 1` |
| `${deviceName} reports $[temperature] °C` | `Oven 1 reports 95 °C` |
| `https://example.com/api/devices/${deviceName}` | `https://example.com/api/devices/Oven 1` |

## What is in the metadata

For a message from a device: `deviceName`, `deviceType` (the name of its profile) and `ts`. Enrichment nodes add more, for example attributes of the device or of its customer.

## Where templates work

In the settings where the node's page says so, among them:

- **to email**: sender, receivers, subject and body.
- **rest api call**: address and headers.
- **create alarm** and **clear alarm**: the alarm type.
- Nodes that publish to a broker or a queue: topic and keys.

Each [node page](/docs/user-guide/rule-engine-2-0/nodes/) lists its settings.

## Good to know

- A placeholder whose key is missing stays as it is written. If you see `${deviceName}` in a sent email, that key was not in the metadata.
- For anything beyond putting values into a text, such as a calculation or a condition, use a **script** node before the node.
