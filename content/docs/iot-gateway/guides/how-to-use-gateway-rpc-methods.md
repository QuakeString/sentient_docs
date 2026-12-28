+++
title = "Service methods of the gateway"
description = "Methods a dashboard or a rule can call on the gateway itself: ping, version, devices, statistics, restart."
aliases = ["/docs/iot-gateway/guides/how-to-use-get-set-rpc-methods/", "/docs/iot-gateway/guides/how-to-use-rpc-modbus-connector/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
Besides the methods of its devices, the gateway answers a few methods itself. You call them on the **gateway device**, from the RPC panel on the gateway's page, from a dashboard widget, or from a rule chain.

| Method | Answer |
|---|---|
| `gateway_ping` | Shows that the gateway is alive |
| `gateway_version` | The running version |
| `gateway_devices` | Its devices, each with the connector it belongs to |
| `gateway_stats` | The statistics of the last period |
| `gateway_restart` | Restarts the gateway program |
| `gateway_remove_provisioned_credentials` | Forgets the credentials received by [provisioning](/docs/iot-gateway/features-overview/provisioning/) |

Every call gets an answer. A method the gateway does not know is answered with an error, not with silence.

## Methods of a connector

Some connectors have methods of their own, for example to browse a PLC. The RPC panel on the gateway's page lists them per connector with their parameters, and you can save a call as a template with **Save Template**.

## Read and write any address: get and set

A device of the Modbus connector answers the two reserved methods `get` and `set` without a key being set up. The parameters name the address in one text:

```text
get  functionCode=3;address=10;type=16int;objectsCount=1
set  functionCode=6;address=10;type=16int;objectsCount=1;value=250
```

Call them on the device, not on the gateway. This is useful for a test. For regular use, set up write keys: see [Write values to devices](/docs/iot-gateway/rpc-write/).

## Related

- [General configuration](/docs/iot-gateway/configuration/)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
