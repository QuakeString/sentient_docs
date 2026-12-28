+++
title = "A dashboard without login"
description = "Show a dashboard on a screen in the hall with a public link: nobody signs in, and the values are live."
weight = 136

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="3.8") }}

Colleagues and customers have a login and see their dashboards after signing in. For a screen in the production hall, use a **public link**: everybody who has the link can open the dashboard, without a login.

You always share a **group** of dashboards, and the devices the dashboard shows must be public too.

## 1. Put the dashboard into a group

1. Open **Dashboards**, then **Groups**, and click **Add entity group**. Give the group a name and click **Add**.
2. Go to all dashboards. In the row of the dashboard, click **Manage owner and groups**, choose the new group and click **Update**.

## 2. Make the group public

1. In the row of the group, click the share symbol and confirm.
2. Open the group and click the chain symbol of the dashboard. This is the public link; the button copies it.

## 3. Make the devices public

The note beside the link says it: the devices must be public too, otherwise the screen stays empty.

1. Open **Devices**, then **Groups**.
2. Make a group with only the devices this dashboard shows, and make it public in the same way.

Everybody who has the link can read the values of these devices, and of no others.

## 4. Open it on the screen

Open the link in the browser of the screen. The dashboard starts at once. Press **F11** for full screen. The values stay live all day.

## Stop sharing

Click **Make private** in the group. The link does not work any more.

## Good habits

- Use a separate group for public dashboards, so nothing becomes public by mistake.
- Do not put buttons, switches or inputs on a public dashboard.
- Treat the link like a password for reading: whoever has it sees the values.

## Related

- [Dashboards](/docs/user-guide/dashboards/)
- [Roles](/docs/administration/roles/) and [Customers](/docs/user-guide/ui/customers/) for people with a login
