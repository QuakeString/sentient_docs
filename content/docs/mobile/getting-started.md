+++
title = "Install the app and sign in"
description = "Get the SENTIENT IIoT app from Google Play, tell it where your server is, and sign in."
aliases = ["/docs/mobile/install-apk/", "/docs/mobile/sign-in/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="9.1") }}

## 1. Install

Open Google Play on an Android phone, search for **SENTIENT IIoT** and install the app.

A phone without Google Play can install the app from its APK file on the release page of SENTIENT IIoT. Take the arm64 file for most phones, and armeabi-v7a for older 32-bit phones. A copy installed from the APK and one from Google Play are signed differently: uninstall one before you install the other.

## 2. Tell the app where your server is

1. Tap **Server** and type the address of your SENTIENT IIoT, the one you use in the browser, for example `https://iot.example.com`.
2. Tap **Test**. The app shows **Connected**.
3. Save.

The app remembers the servers you used, so you can switch between a plant and a test server.

## 3. Sign in

Sign in with your normal email and password. If your account uses two-factor login, the app asks for the code as the browser does.

**With a QR code:** signed in on a PC, open the QR code of the home page or of your profile and scan it with the app. You are signed in without typing. See [Mobile app QR code](/docs/user-guide/ui/mobile-qr-code/).

After signing in, the app offers to unlock with your fingerprint from then on.

## When it does not work

| What you see | What to do |
|---|---|
| **Test** does not connect | The phone does not reach the server. Inside the plant, the phone must be in the Wi-Fi of the plant or on the VPN. Try the address in the phone's browser |
| It connects in the browser, not in the app | The address needs `http://` or `https://` exactly as in the browser, and the port if it is not the usual one |

## Related

- [The app](/docs/mobile/)
