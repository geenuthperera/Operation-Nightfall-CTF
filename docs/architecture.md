# Architecture and service map

## Lab topology

The final lab was operated with two VirtualBox guests:

- **Ubuntu Server:** CTF host, CTFd Docker stack, challenge services.
- **Kali Linux:** player / testing VM.

The player reaches the host through a dedicated VirtualBox host-only network. Use the actual host-only IP configured in your environment; do not assume an address in this example is permanent.

## Service map

| Component | Delivery | Host port | Role |
|---|---|---:|---|
| CTFd | Docker stack | 8000 | Challenges, submissions, prerequisites, scoreboard |
| Stage 1 | systemd + Python HTTP server | 8001 | OSINT profile page and image artifact |
| Stage 2 | File artifact linked from Stage 1 | — | Steganography payload |
| Stage 3 | CTFd text/file artifact | — | Cryptography challenge using layered Base64 / ROT13 encoding |
| Stage 4 | systemd + Flask | 8004 | Intentionally vulnerable web portal |
| Stage 5 | systemd + Python HTTP server | 8005 | Access log and packet capture artifacts |
| Stage 6 | Docker container + OpenSSH | 2222 | Linux privilege-escalation capstone |

The final environment's systemd unit files show Stages 1, 4, and 5 as host-managed services. Stage 6 is delivered in a Docker container. The CTFd platform is separately containerized.

## Network safety

- Bind challenge services to the Ubuntu VM's **host-only interface address**, not a public-facing interface.
- Keep the Kali player VM on the isolated play network during the exercise.
- Check both IPv4 and IPv6 routes and the VirtualBox adapter settings. The archived validation script checks only the absence of a default IPv4 route on Kali; that single result does not prove complete isolation.
- Do not bridge the intentionally vulnerable lab onto a campus or public network.

## Integration flow

`S1 → S2 → S3 → S4 → S5 → S6`

The CTFd prerequisite configuration enforces progression. Each stage's discovered information or artifact supports the next step. The platform validates submitted flags and updates the scoreboard.
