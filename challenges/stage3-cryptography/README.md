# Stage 3 — The Intercepted Transmission

**Domain:** Cryptography (primary); Steganography (source), scripting (supporting)

The challenge uses cryptography as its primary domain, implemented as a layered-encoding exercise rather than encryption. The local build generator applies ROT13 and then Base64 to a message containing a locally configured Stage 3 flag and the Stage 4 URL. The intended solve reverses those layers: Base64 first, then ROT13.

Create the artifact locally:

```bash
export NIGHTFALL_STAGE3_FLAG='REPLACE_WITH_YOUR_STAGE3_FLAG'
export NIGHTFALL_STAGE4_URL='http://YOUR_HOST_ONLY_IP:8004'
python3 scripts/generate_stage3_transmission.py
```

The output is written beneath `build-private/` and is excluded from Git.
