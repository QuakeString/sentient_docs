+++
title = "REST API call"
description = "Make REST API call."
aliases = ["/docs/reference/actions/rest-api-call-plugin-action/", "/docs/reference/plugins/rest/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rest api call** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Make REST API call.

Invokes REST API call to external server.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Endpoint URL pattern** | `http://localhost:8080/api` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Request method** | `POST` |  |
| **Enable proxy** | off |  |
| **Use simple client HTTP factory** | off |  |
| **Parse to plain text** |  | If selected, request body message payload will be transformed from JSON string to plain text, e.g. msg = "Hello,\t"world"" will be parsed to Hello, "world". |
| **Without request body** | off |  |
| **Use system proxy properties** | off |  |
| **Proxy scheme** | `http` |  |
| **Proxy host** | empty |  |
| **Proxy port** | empty |  |
| **Proxy user** | empty |  |
| **Proxy password** | empty |  |
| **Read timeout in millis** | `0` | The value of 0 means an infinite timeout. |
| **Max number of parallel requests** | `0` | The value of 0 specifies no limit in parallel processing. |
| **Max response size (in KB)** |  | The maximum amount of memory allocated for buffering data when decoding or encoding HTTP messages, such as JSON or XML payloads. |
| **Header** |  |  |
| **Credentials** |  |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "restEndpointUrlPattern": "http://localhost:8080/api",
  "requestMethod": "POST",
  "headers": {},
  "useSimpleClientHttpFactory": false,
  "ignoreRequestBody": false,
  "enableProxy": false,
  "useSystemProxyProperties": false,
  "proxyHost": null,
  "proxyPort": null,
  "proxyUser": null,
  "proxyPassword": null,
  "proxyScheme": "http",
  "readTimeoutMs": 0,
  "maxParallelRequestsCount": 0,
  "credentials": {
    "type": "anonymous"
  }
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
