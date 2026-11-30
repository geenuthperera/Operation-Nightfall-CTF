# Deployment notes

This document describes the deployment model and the sanitized examples in this repository. It is not a full VM image or database restore package.

## 1. Virtual machines and network

1. Create an Ubuntu Server VM and a Kali Linux VM in Oracle VirtualBox.
2. Attach the lab-facing network adapters to the same VirtualBox **Host-only Adapter** network.
3. Record the Ubuntu host-only IP and use it consistently for the CTFd port and challenge services.
4. Keep the vulnerable services off bridged/public interfaces. Do not expose ports 8000, 8001, 8004, 8005, or 2222 to the internet.

## 2. CTFd

CTFd is an upstream dependency and is not vendored here. The original deployment archive contained the upstream CTFd source plus `.git`, runtime uploads, logs, and MariaDB data; those items are intentionally not included in this portfolio copy.

Deploy CTFd using the official project and documentation:

- <https://github.com/CTFd/CTFd>
- <https://docs.ctfd.io/>

The saved project materials contain differing version identifiers (the Assignment 01 report, Python package metadata, and runtime module do not all show the same patch version). Verify the version from the running instance before documenting a precise version number or pinning a release for a fresh deployment.

Create a fresh CTFd database and administrator account for a new deployment. Do not restore the original database backup into a public or shared environment.

## 3. Stage 4 Flask service

Install the dependency in a Python virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-stage4.txt
```

Set these values in a private environment file or service manager:

- `NIGHTFALL_BIND_HOST` — Ubuntu host-only IP (the app defaults to `127.0.0.1`).
- `NIGHTFALL_STAGE5_URL` — browser-accessible Stage 5 log URL, normally `http://<Ubuntu-host-only-IP>:8005/access.log`. Use the actual Ubuntu host-only IP; do not use `127.0.0.1` when the player opens the link from Kali.
- `CHIMERA_ADMIN_PASSWORD` — a lab-only value.
- `NIGHTFALL_STAGE4_FLAG` — a locally generated stage flag.

Run the app only in the isolated lab. The SQL query is deliberately vulnerable and must never be used as a production authentication implementation.

## 4. systemd service examples

The files in `deployment/systemd/` are sanitized templates. Before installing them:

- Create a dedicated unprivileged service account (the templates use `ctfuser`).
- Place the project under `/opt/operation-nightfall` or edit the paths.
- Create `/etc/operation-nightfall/network.env` with `NIGHTFALL_BIND_HOST=<Ubuntu host-only IP>`.
- Create `/etc/operation-nightfall/stage4.env` with the Stage 4 flag, lab-only administrator password, and `NIGHTFALL_STAGE5_URL=http://<Ubuntu-host-only-IP>:8005/access.log` (replace the placeholder with the real host-only IP).
- Generate Stage 1 and Stage 5 artifacts into the `build-private/` directories referenced by the templates.
- Set ownership and read permissions so the service account can read only the required files and write only where needed.

Install the service unit templates as `.service` files only after adapting the paths and testing them locally.

## 5. Stage 6 container

Create local secret files (not committed):

- `secrets/nova_password`
- `secrets/final_flag`

The Stage 5 PCAP used in your private lab should contain only the matching dummy SSH credential. Build and run the container from the repository root:

```bash
docker compose -f deployment/stage6/compose.yml up -d --build
```

The Compose example publishes SSH on the host-only address configured by `NIGHTFALL_BIND_HOST`. It fails until both local secret files exist.

## 6. Private challenge artifacts

The original stage image, encoded message, access log, PCAP, database, and flags are not part of this public repository. See `private-artifacts.md` and the Stage 2 / Stage 5 notes for local generation guidance.
