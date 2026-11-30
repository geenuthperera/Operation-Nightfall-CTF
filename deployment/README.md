# Deployment folder

- `systemd/` contains sanitized example units for Stages 1, 4, and 5. Adapt user, paths, environment files, and host-only address before installation.
- `stage6/compose.yml` builds the Stage 6 challenge image and injects runtime-only secret files.
- CTFd itself is an upstream dependency and is not copied into this repository. Follow the official project installation guide.
