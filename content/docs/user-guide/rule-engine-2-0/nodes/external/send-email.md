+++
title = "Send email"
description = "Send email."
aliases = ["/docs/reference/actions/send-mail-action/", "/docs/reference/plugins/mail/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **send email** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Send email.

Sends email message using SMTP server.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Use system SMTP settings** | on |  |
| **Protocol** | `smtp` |  |
| **SMTP host** | empty |  |
| **SMTP port** | empty |  |
| **Timeout ms** | `10000` |  |
| **Enable TLS** | off |  |
| **TLS version** | `TLSv1.2` |  |
| **Enable proxy** | off |  |
| **Proxy host** |  |  |
| **Proxy port** |  |  |
| **Proxy user** |  |  |
| **Proxy password** |  |  |
| **Enter username** | empty |  |
| **Enter password** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "useSystemSmtpSettings": true,
  "smtpHost": null,
  "smtpPort": null,
  "username": null,
  "password": null,
  "smtpProtocol": "smtp",
  "timeout": 10000,
  "enableTls": false,
  "tlsVersion": "TLSv1.2",
  "enableProxy": false
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
