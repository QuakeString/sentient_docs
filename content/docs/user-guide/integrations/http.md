+++
title = "HTTP integration"
description = "Receive data that another system sends as an HTTP POST, and decode it with a data converter."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Use the HTTP integration when another system can call a web address: a cloud service with webhooks, a script, a data logger with HTTP push.

## Set it up

1. Open **Integration center > Integrations**, click **Add integration** and choose **HTTP**.
2. Create or select the [uplink data converter](/docs/user-guide/integrations/decode/).
3. On **Connection**, the **HTTP endpoint URL** is shown. **Copy endpoint URL** copies it. It has this form:

   ```text
   https://<your server>/api/v1/integrations/http/<routing key>
   ```

4. Save, and enter that address in the other system.

| Setting | Meaning |
|---|---|
| **Base URL** | The address of your server as the other system reaches it. It only builds the shown endpoint URL |
| **Routing key** | The secret part of the address. **Generate routing key** makes a new one |
| **Enable security (Headers filter)** | Accept a request only when it carries the header names and values you list |
| **Replace response status from 'No-Content' to 'OK'** | For senders that treat an empty answer as an error |
| **Metadata** | Pairs that are handed to the decoder with every message |

## Send a message

```bash
curl -X POST "https://<your server>/api/v1/integrations/http/<routing key>" \
  -H "Content-Type: application/json" \
  -d '{"serial": "FM-1001", "fw": "2.4.1", "flow": 12.7, "total": 48213}'
```

The body is handed to the decoder as it is. The answer tells what happened:

| Answer | Meaning |
|---|---|
| 200 with `status: ok`, `deviceName`, `messagesRouted` | Decoded and passed on |
| 400 | The decoder failed or its result was not usable. The text says why |
| 403 | The integration is disabled |
| 404 | No integration has this routing key |

The address needs no sign-in: whoever knows the routing key can send. Treat the key as a password, use HTTPS, and add a headers filter where the sender can set headers.

## Other services that push over HTTP

The types OceanConnect, Particle, T-Mobile IoT CDP, Tuya, KPN and Custom work the same way: the service posts to the endpoint URL and your decoder reads its format.
