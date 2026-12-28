+++
title = "Installation options"
description = "The three ways to run SENTIENT Gateway: Docker, Windows installer and Linux packages."
aliases = ["/docs/iot-gateway/install/deb-installation/", "/docs/iot-gateway/install/rpi/", "/docs/iot-gateway/install/docker-installation/", "/docs/iot-gateway/install/docker-windows/", "/docs/iot-gateway/install/windows/", "/docs/iot-gateway/install/pip-installation/", "/docs/iot-gateway/install/rpm-installation/", "/docs/iot-gateway/install/source-installation/", "/docs/iot-gateway/install/upgrade-instructions/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
SENTIENT Gateway is one program. Choose how to run it by the computer you have.

| Way | Use when | Page |
|---|---|---|
| **Docker** | The computer has Docker. The quickest way, and the one SENTIENT IIoT gives you a ready file for | [Getting started](/docs/iot-gateway/getting-started/), [Linux and Docker](/docs/iot-gateway/install-linux/) |
| **Windows installer** | A Windows PC without Docker | [Install on Windows](/docs/iot-gateway/install-windows/) |
| **Linux package** | Debian, Ubuntu, Fedora or Arch without Docker | [Linux and Docker](/docs/iot-gateway/install-linux/) |

In all three, the gateway needs only three things to link to SENTIENT IIoT: the address of the server, the MQTT port and the access token of the gateway. They are in the file you download under **Launch command**. The Windows installer asks for that file.

## Which connectors need more

| Connector | Needs |
|---|---|
| BLE | A Bluetooth adapter. In Docker, the Bluetooth service socket of the host |
| ODBC | The Docker image, which holds the database drivers |
| CAN | Linux with a SocketCAN interface. In Docker, the host network |
| PROFINET, EtherCAT | A network card in the device network, and the host network in Docker |
| Serial ports (Modbus RTU, Serial) | In Docker, the port passed to the container with `devices:` |

## Update

- Docker: change the version in the compose file, or use `latest`, then run `docker compose pull` and `docker compose up -d`.
- Windows and Linux: install the new version over the old one. The configuration stays.

The configuration is kept in SENTIENT IIoT and on the gateway, so nothing has to be entered again.
