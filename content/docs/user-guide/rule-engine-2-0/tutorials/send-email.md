+++
title = "Send an email from a rule chain"
description = "Build an email from a message with the to email node and send it with the send email node."
aliases = ["/docs/tutorials/send-email/", "/docs/user-guide/rule-engine-2-0/tutorials/send-email-html/", "/docs/user-guide/rule-engine-2-0/tutorials/send-email-to-customer/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
For an email when an alarm is raised, use [notifications](/docs/user-guide/notifications/): you choose who gets it and what it says, without a rule chain. Send from the rule chain when the email depends on something only the rule chain knows.

## Before you start

Do the steps of [Your first rule chain](/docs/user-guide/rule-engine-2-0/re-getting-started/) once: there you make a rule chain of your own, link it to a device profile and send a value. The scripts on this page are written in Rhai. In each script node, choose **Rhai** as language.

## What you need

A mail server that SENTIENT IIoT may use. The system administrator enters it once under **Settings**, **Mail server**, and checks it there with **Send test mail**.

## The rule chain

… → **create alarm** → (Created) → **to email** → (Success) → **send email**

1. From **Transformation**, add **to email**:

| Setting | Value |
|---|---|
| From | The sender, for example `plant@example.com` |
| To | One or more addresses, separated by commas |
| Subject | `High temperature on ${deviceName}` |
| Body | `${deviceName} reports $[temperature] °C.` |

`${...}` takes a value from the metadata, `$[...]` from the data of the message.

2. From **External**, add **send email**. Leave **Use system SMTP settings** ticked.
3. Link **create alarm** to **to email** with **Created**, and **to email** to **send email** with **Success**.

With **Created**, one email is sent when the alarm is raised, and none for every further value above the limit.

## HTML

Set **Mail body type** of **to email** to HTML and write the body as HTML.

## When no email arrives

Link **send email** with **Failure** to a **log** node, or switch on debug for failures on it. The event shows the answer of the mail server. Most often the sender address is not allowed for the account of the mail server.
