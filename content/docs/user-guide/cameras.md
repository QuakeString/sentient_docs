+++
title = "Cameras"
description = "Live CCTV pictures on dashboards: find cameras on the network, add them, show them next to a machine's values and alarms, record alarm clips and play back."

[extra]
status = "checked"
checked = "4.4.3.38"
+++
Put a camera on a critical point of the plant, such as the discharge of a belt conveyor or the feed area of a furnace, and watch it on the same dashboard as that machine's values and alarms. SENTIENT IIoT shows the live picture in the browser; nothing needs to be installed on the operator's computer.

![A dashboard with a camera tile showing live values and an alarm banner, and a grid of cameras](/images/st/cameras-dashboard.webp)

## How it works

- A **camera is a device** with the device profile **Camera**. It has everything a device has: attributes, telemetry (`cameraOnline` shows whether the picture arrives), alarms, relations, a customer.
- SENTIENT IIoT's **video relay** fetches the picture from the camera only while someone is watching it, and passes it on to the browsers. A camera is asked for one picture however many people watch it.
- Browsers get the picture over **WebRTC** (under a second behind). When port 8189 of the server cannot be reached, the picture falls back to **HLS** through SENTIENT IIoT's own web port (a few seconds behind).
- Any camera that sends **RTSP** with **H.264** works: Hikvision, Dahua, Bosch, CP Plus, HiFocus, Axis, Uniview and other ONVIF cameras, and the channels of a network video recorder (NVR).
- Camera passwords are stored encrypted, and browsers never see a camera's address or login.

## Turn cameras on

Cameras are off until you turn them on; an installation without cameras runs nothing extra.

**SENTIENT Platform Manager:** open **Platform settings**, **Network**, switch **Cameras** on and apply. SENTIENT IIoT restarts with the video relay. Here you can also set:

| Setting | When to change it |
|---|---|
| **Address browsers use for video** | The server sits behind NAT or a proxy, so browsers reach it by another address than the one in their address bar. |
| **Networks Find cameras scans** | The cameras are on another network than the server, e.g. `10.1.4.0/24`. |

**Docker Compose:** start the stack with the `cameras` profile and `SENTIENT_VIDEO_ENABLED=true`, for example

```bash
SENTIENT_VIDEO_ENABLED=true docker compose -f docker/docker-compose.timescaledb.yml --profile cameras up -d
```

Open port **8189** (UDP and TCP) in the server's firewall for the pictures. The cameras need no port opened: the server connects to them.

## Find cameras on the network

Open **Entities**, **Cameras**, then **Add camera**, **Find cameras**.

![Find cameras: the cameras found, their make and streams, and the login for the ticked cameras](/images/st/cameras-find.webp)

1. SENTIENT IIoT searches the server's networks (or the **IP range** you give) for ONVIF cameras and for devices with an open video port (554). A recorder shows with its channels.
2. Tick the cameras to add and enter their **User** and **Password**. A camera that refuses the login gets its own fields in its row.
3. **Read cameras** asks each ticked camera for its make, model and stream addresses. A camera without ONVIF is tried with the usual stream paths of the common makes.
4. Change the names if you like, pick a **Customer** if the cameras belong to one, and **Add**.

Cameras that are already in SENTIENT IIoT show as **Already added**.

## Add a camera by its address

**Add camera**, **Add camera by address** (or **Enter address by hand** in Find cameras) opens the camera settings:

![Camera settings with a successful test and the live picture](/images/st/cameras-settings.webp)

| Field | Meaning |
|---|---|
| **Main stream** | The full picture, an `rtsp://` address such as `rtsp://10.1.4.21:554/Streaming/Channels/101` |
| **Sub stream** | Optional smaller picture of the same camera; grids of several cameras use it, which saves network |
| **User**, **Password** | The camera's login. A login written in the address moves here |
| **Transport** | How the video comes from the camera: **TCP** works through most networks |
| **Watches** | The machine or area the camera looks at, e.g. the asset *Conveyor CV-3* |

**Test connection** asks the camera with these settings and shows its live picture, the picture size and how long the connection took.

## Show cameras on a dashboard

Add the widget **Camera** from the bundle **Video**.

- **One camera:** use the camera device as the datasource.
- **The cameras of a machine:** use the machine (the asset or device the cameras **Watch**) as the datasource. Add its keys, such as belt speed and load, and they show over the picture. An active alarm of the machine puts a banner with its severity and a coloured border on the picture.
- **A grid:** use an alias that finds several cameras, e.g. all devices of the profile **Camera**. **Columns** sets the grid; **Stream** **Auto** uses the sub stream in a grid.

Each picture has **Playback**, **Save a picture** (a snapshot to your computer) and **Full screen**. A picture that is not on screen stops after a short while and starts again when it comes back into view.

## Recording and clips

Each camera records in one of three ways, set under **Recording** in its settings:

| Record | What is kept |
|---|---|
| **Alarm clips** (default) | A rolling 15 minutes, so a clip can start before the alarm. Only saved clips are kept longer. |
| **Continuous** | Everything, for the hours set in **Keep** (48 by default). Uses the most disk space. |
| **Off** | Nothing: no clips and no playback. |

The recordings stay on the server (the volume `st-video-data`). Saved clips, each a video and a picture, are kept for 90 days.

**Cameras on a recorder.** When a camera's stream comes from a channel of a Hikvision, HiFocus, Dahua or CP Plus recorder, set **Recorder** to that make (Find cameras does it for you). The recorder keeps the video itself, so SENTIENT IIoT records nothing again: playback and clips play straight from the recorder. Other recorders (ONVIF only) give the live picture, and SENTIENT IIoT records it as for a camera.

### Playback

**Playback** on a camera picture (or in the Cameras list) shows a bar of the last 1, 6 or 24 hours with the recorded stretches marked. Click on the bar to play from that time; the arrow keys step a minute. **Save clip** keeps 30 seconds around the play position, or the last 30 seconds when the live picture shows.

![Playback: the recorded stretches on a time bar and Save clip](/images/st/cameras-playback.webp)

### Clips page

**Entities**, **Cameras**, **Clips** lists the saved clips with their picture, camera, time and reason. Click one to play it, download it or open the camera. Filter by camera and time. A clip that is still being copied shows **Saving** and turns playable a few seconds after its end.

![The Clips page](/images/st/cameras-clips.webp)

### Camera clip rule node

The rule node **camera clip** (Action) saves a clip when a message passes, typically when an alarm starts:

1. Open the rule chain that handles alarms, for example the **Root Rule Chain**.
2. Add **camera clip** and connect **Device Profile Node** to it with **Alarm Created**.
3. Leave **Cameras** on **Of the originator**: the clip comes from the originator itself when it is a camera, and from the cameras whose **Watches** setting names it (the cameras on the conveyor whose alarm started). **One camera** always uses the camera you pick.
4. **Before the event** and **After the event** set the length (10 s and 20 s by default, at most 300 s each).

On an alarm message the clip belongs to the alarm and shows in the alarm's details, under **Clips**. The node adds `cameraClipIds`, `cameraClipCount` and `cameraClipUrl` to the message metadata. Put `${cameraClipUrl}` in a notification template to send a link to the clip with the alarm email or message.

A ready-made rule chain with this node is in [alarm-camera-clips.json](/files/alarm-camera-clips.json): **Rule chains**, **Import rule chain**, then connect **Device Profile Node** to it with **Alarm Created**.

Clips can also be saved over the REST API: `POST /api/camera/{deviceId}/clip` with `startTime` and `endTime` (epoch milliseconds).

## Cameras at remote sites

When SENTIENT IIoT runs in the cloud or at head office and the cameras are on a plant network, the plant runs [SENTIENT Edge](/docs/edge/) with its **Cameras** switch on. The relay beside the edge reads the cameras; nothing at the plant needs to accept connections from outside.

1. On the server, add the camera as usual (find it, or give its address and login). The server cannot reach it, so **Test connection** fails there; that is expected.
2. Assign the camera's device to the plant's edge (**Edge instances** › the edge › **Edge devices**). The server sends the camera's settings to the edge, which puts the camera on its own relay.
3. Open the camera on the server. The server asks the edge to send the picture, and the edge's relay sends it out to the server's port **8890/udp**, encrypted with a key of that site. It stops sending a little after the last viewer closes the picture, so a plant link carries video only while someone watches.

The server's port 8890/udp has to be open from the plants (firewall and cloud security group). The edge sends to the address it uses to reach the server; set `SENTIENT_VIDEO_SITE_HOST` on the edge when video should go to another address.

On the edge itself the camera works like any local camera: live view, recording, clips and the **Camera clip** rule node all run at the plant. Playback of the plant's recordings and clips is on the edge's own pages; the server shows the live picture.

## Privacy masks

Areas a camera must not show, such as a neighbour's window or a desk, are hidden under **Privacy masks** in the camera settings: drag on the picture to draw an area, the cross removes one. The areas are covered in every picture SENTIENT IIoT shows: live, playback, clips and their pictures. A downloaded clip file is the camera's full picture.

## SCADA symbol

The SCADA symbol **HP CCTV camera** (bundle **General high-performance SCADA symbols**) marks where a camera films on a SCADA screen. It shows whether the camera is online (the `cameraOnline` time series that SENTIENT saves for each camera), flashes on an alarm, and **On click** can open a dashboard state with the **Camera** widget for that camera.

## Camera licence

A licence sets how many cameras (and recorder channels) a server may have: 4 without a licence or on Basic, 8 on Professional, 16 on Advance, unlimited on Enterprise. Adding a camera past the limit is refused with a message that says so.

## Who can watch

Watching a camera needs the right **View video** on the camera (Devices). Tenant users and read-only users have it by default; take it away in a role to hide the pictures from someone who may still see the device. Every time someone starts watching, or plays back a recording, the audit log records a **Video viewed** line with the user, the camera and, for playback, the time played.

## When there is no picture

| What you see | What to check |
|---|---|
| **Cameras are off on this server** | Turn cameras on (above). |
| **The camera's Edge did not send the video** | A camera at a remote site: the edge is connected (its status page), its **Cameras** switch is on, and port 8890/udp of the server is open from the plant. |
| **No picture from the camera** | The address, login and network path from the server to the camera; **Test connection** in the camera settings says what failed. |
| The **HLS** chip instead of **LIVE** | Port 8189 of the server is closed between the browser and the server. The picture still plays, a few seconds behind. |
| **Test connection** says the codec plays only in some browsers | The camera sends H.265. Set its stream to H.264 in the camera's own settings for a picture in every browser. |
