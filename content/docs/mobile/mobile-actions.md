+++
title = "Actions for the phone"
description = "Let a button on a dashboard use the phone: take a photo, scan a QR code, read the location, open a map, call a number."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A dashboard opened in the app can use what a phone has and a PC lacks: the camera, the position, the telephone. You set this up as an **action** of a widget, with the type **Mobile action**.

## The mobile actions

| Mobile action type | Does |
|---|---|
| **Take photo** | Opens the camera and hands the photo to your function, for example to store it with a work order |
| **Take picture from gallery** | Lets the user pick a picture from the phone |
| **Scan QR Code** | Scans a code and hands you its text, for example to open the machine it names |
| **Get phone location** | Hands you latitude and longitude of the phone |
| **Open map location** | Opens the map app at a position |
| **Open map directions** | Opens the map app with the way to a position |
| **Make phone call** | Opens the dialler with a number |
| **Take screenshot** | Takes a picture of the dashboard |
| **Device provision** | Starts the app's flow to add a device |

## Add one

1. Open the dashboard in the browser, edit the widget and open its **Actions**.
2. Add an action. Choose where it starts, for example a button in the header of the widget or a click on a row.
3. Choose the type **Mobile action** and the **Mobile action type**.
4. Each type has small functions for you to fill in: what to pass to the phone (a position, a number), what to do with the result (the photo, the scanned text), and what to do on an error. Each comes with a working example that you change.

## Example: scan a machine and open it

A button with **Scan QR Code**. In the function that gets the result, the scanned text is the name of the device; open the state of the dashboard that shows this device. On the shop floor, a technician scans the label on a machine and sees its values.

## Good to know

- Mobile actions do something only in the app. In a browser on a PC, the button does nothing, so hide it there or say so in its name.
- The first use of the camera or the position makes the phone ask the user for permission.

## Related

- [Widget actions](/docs/user-guide/ui/widget-actions/)
