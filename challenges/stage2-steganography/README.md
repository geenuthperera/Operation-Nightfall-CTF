# Stage 2 — Hidden in the Portrait

**Domain:** Steganography

The original challenge uses a JPEG artifact carrying a hidden text payload. The actual image and payload are intentionally not included in this public portfolio copy because they contain the original answer material.

## Prepare private local artifacts

1. Place a team-owned, non-sensitive JPEG at `build-private/stage2/briefing.jpg`.
2. Set `NIGHTFALL_STAGE2_FLAG` and `STEGO_PASSWORD` in your local environment.
3. Generate the payload and embed it locally:

```bash
mkdir -p build-private/stage2
printf '%s' "$NIGHTFALL_STAGE2_FLAG" > build-private/stage2/secret.txt
steghide embed \
  -cf build-private/stage2/briefing.jpg \
  -ef build-private/stage2/secret.txt \
  -p "$STEGO_PASSWORD"
```

Copy the generated JPEG into the Stage 1 web root only for your isolated lab. Never commit the generated image, flag, or password.

## Intended learning outcome

Distinguish ordinary image metadata from an embedded payload and recover it with a steganography tool.
