+++
title = "Inspection routes"
description = "Planned rounds from machine to machine for what no sensor sees: readings, checks and photos on a phone, with work orders for what is wrong."
weight = 155

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="7.6") }}

A leaking seal, a loose guard, an unusual noise: no sensor sees them. With **inspection routes**, your people walk from machine to machine and check what sensors do not measure.

## Make a route

1. Open the dashboard **Inspection routes** and click **Add route**.
2. Type a name and choose the area.
3. Say when the round starts and how long it may take, for example every day at 6 in the morning, one hour at most. A round can be due per day, shift, week or month, in the time zone of the route.
4. Click **Add machine** and tick the machines for this round.
5. Each machine comes with the usual checks for its type. For a motor: temperature, cooling openings and noise. Change them as you need: a check is a reading with limits, a choice, or a photo. A value that a sensor already measures is filled in by itself.
6. Choose who does the round, and who is told when it is late.
7. **Save**. The first round comes at the next due time.

**Print labels** gives a sticker for each machine. Scanned with the phone, it opens the right machine in the round.

## Do a round

A round that is due shows in the list. It works on a phone.

1. Click **Start round**. The first machine opens.
2. Type the readings, for example both pressure gauges. Values from sensors are already there. Each reading is checked against its limit.
3. Answer the checks. For something wrong, for example a leak, choose it, write what you see and take a photo. **Create work order** is already ticked, so the maintenance team knows at once.
4. Click **Next machine**, and go on to the last one.

Without connection, the entries stay on the phone until it is back, and they are kept through a reload.

## After the round

The finished round is in the list, and what was wrong has a [work order](/docs/asset-health/work-orders/) with its value, comment and photos. **View report** shows each result with its limit, and can be downloaded as PDF.

The person assigned is told when a round is due. When a round is late, the people you chose get a message.

## Related

- [Work orders](/docs/asset-health/work-orders/)
- [Notifications](/docs/user-guide/notifications/)
