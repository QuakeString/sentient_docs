+++
title = "Cameras"
description = "Live CCTV pictures on dashboards: find cameras on the network, add them, and show them next to a machine's values and alarms."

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

Each picture has **Save a picture** (a snapshot to your computer) and **Full screen**. A picture that is not on screen stops after a short while and starts again when it comes back into view.

## Who can watch

Watching a camera needs the right **View video** on the camera (Devices). Tenant users and read-only users have it by default; take it away in a role to hide the pictures from someone who may still see the device. Every time someone starts watching, the audit log records a **Video viewed** line with the user and the camera.

## When there is no picture

| What you see | What to check |
|---|---|
| **Cameras are off on this server** | Turn cameras on (above). |
| **No picture from the camera** | The address, login and network path from the server to the camera; **Test connection** in the camera settings says what failed. |
| The **HLS** chip instead of **LIVE** | Port 8189 of the server is closed between the browser and the server. The picture still plays, a few seconds behind. |
| **Test connection** says the codec plays only in some browsers | The camera sends H.265. Set its stream to H.264 in the camera's own settings for a picture in every browser. |
