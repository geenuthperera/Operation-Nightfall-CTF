# Operation Nightfall

**A story-driven, six-stage Capture-the-Flag (CTF) cybersecurity lab**

Operation Nightfall is a university group project built as a chained CTF Play Box. Players follow a fictional investigation through six challenges covering OSINT/reconnaissance, steganography, cryptography (implemented through layered Base64 and ROT13 encoding), web security, digital forensics, and Linux/system security with privilege escalation. Supporting domains include networking, reverse engineering, programming/scripting, and related security concepts.

> **Portfolio release notice:** This repository is a sanitized public-facing version of the project. Live flags, passwords, credential-bearing packet captures, CTFd database/export files, runtime logs, and private challenge artifacts are intentionally excluded. The project is designed for an isolated lab; it is not a public internet service.

## Project at a glance

- **6 chained stages** with prerequisite-based progression
- **10 cybersecurity domains** across foundational, offensive, defensive, and supporting areas: OSINT, steganography, cryptography, web security, digital forensics, networking, reverse engineering, Linux/system security, programming/scripting, and miscellaneous skills
- **CTFd** for challenge delivery, flag submission, prerequisites, and scoreboard
- **Ubuntu Server + Kali Linux** virtual machines on a VirtualBox host-only lab network
- **Docker / Docker Compose**, Python, Flask, SQLite, OpenSSH, systemd, and common security tools
- **Integration validation script** to check platform and service availability from the player VM

## Challenge pathway

| Stage | Challenge | Primary area | Intended difficulty | Points |
|---|---|---|---:|---:|
| S1 | The Careless Operative | OSINT / reconnaissance | Easy | 50 |
| S2 | Hidden in the Portrait | Steganography | Easy+ | 75 |
| S3 | The Intercepted Transmission | Cryptography (layered encoding) | Moderate | 100 |
| S4 | Breach the Control Panel | Web security / SQL injection | Moderate | 125 |
| S5 | Trace the Operation | Digital forensics / network analysis | Moderate–Hard | 150 |
| S6 | Shutdown NIGHTFALL | Linux/system security / privilege escalation | Hard capstone | 200 |

The completed playtest documented by the project report reached **700 points across six successful stage submissions**.

## Architecture

```mermaid
flowchart LR
    K[Kali Linux<br/>Player VM] -->|Host-only network| U[Ubuntu Server<br/>CTF Host VM]
    U --> C[CTFd platform<br/>Docker stack :8000]
    U --> S1[Stage 1<br/>HTTP :8001]
    U --> S4[Stage 4<br/>Flask :8004]
    U --> S5[Stage 5<br/>Artifacts :8005]
    U --> S6[Stage 6<br/>SSH container :2222]
    S1 -. image artifact .-> S2[Stage 2<br/>Steganography]
    C -. encoded artifact .-> S3[Stage 3<br/>Cryptography]
```

Stages 2 and 3 are artifact-based steps rather than separate network listeners. The final working environment uses systemd-managed services for Stages 1, 4, and 5, and a Docker container for Stage 6. CTFd is run as a separate Docker-based platform stack.

See [`docs/architecture.md`](docs/architecture.md) for the service map and [`docs/deployment.md`](docs/deployment.md) for setup notes.

## Technology stack

| Layer | Technologies |
|---|---|
| Virtualization and isolation | Oracle VirtualBox, host-only networking, Ubuntu Server, Kali Linux |
| CTF platform | CTFd |
| Containerization | Docker, Docker Compose |
| Web challenge | Python, Flask, SQLite |
| Challenge services | Python HTTP server, OpenSSH, systemd |
| OSINT / steganography | Browser source inspection, `exiftool`, `steghide` |
| Cryptography / scripting | Base64, ROT13, CyberChef, Python |
| Web testing | Browser developer tools, Burp Suite / command-line inspection |
| Forensics | `grep`, `awk`, Wireshark, `tshark` |
| Linux challenge | `ssh`, `sudo`, `find`, GCC, SUID analysis |

## My contribution — Member 4

**Integration, Testing & Documentation**

- Integrated the six-stage progression and checked challenge dependencies and flag flow.
- Prepared and ran an automated validation script from the Kali player VM.
- Recorded service-connectivity and network-route test results.
- Contributed to end-to-end playtesting, risk review, and technical documentation.
- Preserved deployment, service, and test artifacts for reproducibility.

The project was completed by a four-member group. Individual challenge implementation is documented separately by the respective challenge owners.

## Validation evidence

The archived Kali validation run recorded **6 checks passed and 0 failed**. The current validation script includes an additional Stage 4-to-Stage 5 dashboard-link check, so rerunning it performs 7 checks:

1. CTFd HTTP endpoint responded successfully.
2. Stage 1 HTTP endpoint responded successfully.
3. Stage 4 HTTP endpoint responded successfully.
4. Stage 5 artifact endpoint responded successfully.
5. The Stage 4 dashboard exposed its Stage 5 download URL, and the validation script received HTTP 200 from that URL.
6. Stage 6 SSH port was reachable.
7. Kali had no default IPv4 route in the tested play configuration.

The script is in [`scripts/nightfall-validation.sh`](scripts/nightfall-validation.sh). Run it again against your own host-only IP before relying on those results. The route check is a basic indicator only; it is not a comprehensive network-isolation audit or a challenge-solvability test.

See [`docs/testing-and-validation.md`](docs/testing-and-validation.md) for scope, historical results, and test limitations.

## Repository structure

```text
.
├── challenges/
│   ├── stage1-osint/             # Sanitized HTML template
│   ├── stage2-steganography/     # Private artifact build notes
│   ├── stage3-cryptography/      # Layered-encoding build notes
│   ├── stage4-web/               # Sanitized intentionally vulnerable Flask app
│   ├── stage5-forensics/         # Synthetic log build notes
│   └── stage6-privesc/           # Sanitized Docker challenge template and C source
├── deployment/
│   ├── stage6/                   # Docker Compose example
│   └── systemd/                  # Sanitized service unit templates
├── docs/                         # Architecture, deployment, testing, risk and release notes
├── scripts/                      # Artifact generators and integration validator
├── .env.example
├── .gitignore
└── README.md
```

## Getting started

This sanitized portfolio copy deliberately does **not** contain all private CTF artifacts, so it is not a one-command restoration of the original live box.

1. Use two virtual machines: Ubuntu Server as the CTF host and Kali Linux as the player.
2. Configure a VirtualBox host-only network and identify the Ubuntu host-only IP.
3. Deploy CTFd from its official upstream project: <https://github.com/CTFd/CTFd>. Do not copy the original project database or `.data` directory into this repository.
4. Install the Stage 4 dependency with `python3 -m pip install -r requirements-stage4.txt` in a virtual environment.
5. Copy `.env.example` to `.env` and replace the placeholders. Set `NIGHTFALL_BIND_HOST` to the Ubuntu host-only IP for VM access, and set `NIGHTFALL_STAGE5_URL` to `http://YOUR_UBUNTU_HOST_ONLY_IP:8005/access.log` so the player's browser can reach the Stage 5 artifact service. Keep `.env` private.
   Load the variables and start Stage 4 from the repository root:
   ```bash
   set -a
   . ./.env
   set +a
   python challenges/stage4-web/app.py
   ```
6. Generate private stage artifacts with the scripts under `scripts/` and supply team-created image/PCAP assets locally.
7. Follow the systemd and Stage 6 examples under `deployment/`.
8. From Kali, run `bash ./scripts/nightfall-validation.sh YOUR_UBUNTU_HOST_ONLY_IP`.

Detailed notes and limitations are in [`docs/deployment.md`](docs/deployment.md). The deliberately vulnerable challenges must only be reachable through the isolated lab network.

## Safety and responsible use

Operation Nightfall contains intentionally vulnerable applications and privilege-escalation configurations for educational use. Run it only on systems you own or are authorized to test, inside a dedicated host-only lab network. Never expose challenge ports to the public internet or campus networks. Never reuse the lab passwords on real systems.

## Third-party components

CTFd, Docker, Flask, Ubuntu, Kali Linux, and the security tools used by the project remain the property of their respective maintainers. This repository documents their use; it does not redistribute the CTFd source tree.

## License

This project is released under the MIT License. See [`LICENSE`](LICENSE).

The MIT License applies to the original project materials included in this repository. CTFd and other third-party components remain subject to their respective licenses.
