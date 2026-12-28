+++
title = "Claiming devices"
description = "Let a customer take a device into their account by themselves, with a secret that comes with the device."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A manufacturer ships devices to customers it does not know yet. With claiming, a customer adds the device to their own account: they type the name of the device and a secret, for example from a sticker or a QR code on it.

## How it works

1. The device exists in SENTIENT IIoT and belongs to no customer.
2. The device announces that it may be claimed with a secret, for a limited time.
3. A user of a customer enters the device name and the secret. The device is assigned to that customer.

## The device announces it

Over MQTT, publish to `v1/devices/me/claim`:

```json
{"secretKey": "A1B2C3", "durationMs": 60000}
```

`durationMs` is how long the device stays claimable. Over CoAP, POST the same to `/api/v1/<access token>/claim`. Devices behind a gateway are announced on `v1/gateway/claim`.

A typical device does this when the user presses a button on it.

## The customer claims it

Put the **Claim device** widget on a dashboard of the customer. The user types the device name and the secret key and clicks the button.

Only users of a customer can claim. A program can do the same over the [REST API](/docs/reference/rest-api/):

```bash
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"secretKey": "A1B2C3"}' \
  http://localhost:8080/api/customer/device/<device name>/claim
```

`DELETE` on the same address gives the device back: it then belongs to no customer and can be claimed again.

## Good to know

- The user needs the permission to claim devices in their [role](/docs/administration/roles/).
- When the time has run out, the device must announce itself again.
