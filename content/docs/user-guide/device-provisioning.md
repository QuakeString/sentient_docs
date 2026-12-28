+++
title = "Device provisioning"
description = "Let devices register themselves at first start with a key and a secret from their device profile."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
With provisioning, a device registers itself the first time it is switched on. It presents a key and a secret that all devices of a series share, and gets its own access token back. Nobody has to create each device by hand.

## 1. Allow it in the device profile

Open the [device profile](/docs/user-guide/device-profiles/#device-provisioning), tab **Device provisioning**, and choose a strategy:

- **Allow to create new devices**: any device that knows key and secret is created.
- **Check for pre-provisioned devices**: only devices you created or imported before get their credentials.

Copy the **Provision device key** and the **Provision device secret** into the firmware of the devices.

## 2. The device asks

Over HTTP:

```bash
curl -X POST http://<address of SENTIENT IIoT>/api/v1/provision \
  -H "Content-Type: application/json" \
  -d '{"deviceName": "Oven 7", "provisionDeviceKey": "<key>", "provisionDeviceSecret": "<secret>"}'
```

Over MQTT, the device connects with the user name `provision`, subscribes to `/provision/response` and publishes the same JSON to `/provision/request`.

`deviceName` is needed. A good name is one the device knows by itself and that is unique, such as its serial number or MAC address.

## 3. The answer

```json
{"status": "SUCCESS", "credentialsType": "ACCESS_TOKEN", "credentialsValue": "db4275eb2d17489f8df7"}
```

The device stores `credentialsValue` and from then on connects with it as its access token.

| Answer | Meaning |
|---|---|
| `SUCCESS` | The device is registered; the value is its access token |
| `FAILURE`, "Device with this name already exists!" | The name is taken. A device asks only once and must keep its token |
| `NOT_FOUND`, "Provision data was not found!" | Key or secret is wrong |

All answers and the limits are listed under [Device profiles](/docs/user-guide/device-profiles/#provisioning-answers).

## Good to know

- Treat the secret like a password. Whoever has key and secret can add devices to your tenant.
- A device that lost its token cannot ask again under the same name. Delete the device, or give it new credentials by hand.
- For devices with certificates, use the strategy **X509 Certificates Chain**; the device then needs no key and secret.
- [SENTIENT Gateway](/docs/iot-gateway/features-overview/provisioning/) can register itself the same way.
