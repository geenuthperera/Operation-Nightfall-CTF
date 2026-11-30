# Stage 5 — Trace the Operation

**Domains:** Digital forensics, networking and log analysis

The original challenge combines an access log with a PCAP file. The access log carries a locally generated encoded flag marker; the PCAP is intended to be investigated in Wireshark to recover lab-only SSH credentials for Stage 6.

The original log and PCAP are deliberately excluded from this public copy because they contain answer material and test credentials.

## Generate a sanitized log locally

```bash
export NIGHTFALL_STAGE5_FLAG='REPLACE_WITH_YOUR_STAGE5_FLAG'
python3 scripts/generate_stage5_access_log.py
```

The generated log is saved under `build-private/stage5/access.log`.

## PCAP handling

Create a fresh capture using dummy credentials on the isolated host-only lab network. Do not use personal, campus, or reusable credentials. Keep the capture in the ignored `build-private/` directory and do not commit it.
