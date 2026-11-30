# Stage 6 — Shutdown NIGHTFALL (Capstone)

**Domains:** Linux system security, privilege escalation and basic reverse engineering

The challenge image intentionally includes a constrained `sudo` rule and a SUID demonstration binary. It is deliberately vulnerable and must only be run inside the isolated CTF network.

## Runtime secrets

The public repository does not contain the original SSH password or final flag. Create these files locally (never commit them):

- `secrets/nova_password`
- `secrets/final_flag`

The password used here must match the lab-only credential you generate for the Stage 5 PCAP. Then start the service using `deployment/stage6/compose.yml`.

The entrypoint reads the secrets from Docker Compose secret mounts when the container starts. The values are not baked into the image layers.

## Important

The `sudo`/SUID behavior is intentionally unsafe. Do not expose port 2222 to a public or institutional network and do not reuse any password from another system.
