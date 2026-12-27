+++
title = "Reports, scheduler and notifications"
description = "Which scheduled work runs on a SENTIENT Edge and which stays on the server."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
## Scheduler events

A scheduler event that acts on one device or asset runs on the edge that holds it alone: an attribute update, a command, a custom message, a recipe send. It also runs while the edge is offline. If the device is assigned to several edges, or to none, the server runs the event.

You create and change scheduler events on the server. On the edge they are read-only. A recipe send that an edge ran on schedule appears in the server's send history.

## Reports

A report schedule has a **Run on** choice: the server or one edge.

- **Run on the server**: the default. The server has the data of every edge, so a report over several sites belongs here.
- **Run on an edge**: the schedule and its template go to that edge. The edge makes the report from its own data, at the scheduled time, also without the server. This is meant for shift reports that must be ready at the site at the end of the shift.

A report covers the time window that ends at its scheduled time, also when it is made late. Reports that were missed because the edge was switched off are made after it starts, each with its own window.

Every report an edge makes goes up to the server once, with its file. On the server, the **Generated on** column of **Reports** names the edge. Under **Run on**, the schedule dialog warns when the template reads a device or asset that the chosen edge does not hold.

On the edge, **Reporting** shows the templates and schedules read-only, and the reports with view, download and delete. You can also make a report on demand from a synced template.

## Notifications

An edge delivers notifications in the app only. A notification that needs email, SMS or a chat channel is passed to the server, which sends it once; the passwords and tokens of those channels stay on the server. Alarm notifications are sent by the server's own rules when the alarm arrives there, also after an outage.

## Recipes

Recipes and their data follow their device to its edge. On the edge they are read-only except **Send**: the send runs on the edge, and its history reaches the server.
