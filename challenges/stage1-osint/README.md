# Stage 1 — The Careless Operative

**Domain:** OSINT / reconnaissance

`index.html.template` is a sanitized version of the profile page. The original flag and the specific password clue have been replaced. Generate the local page with `scripts/generate_stage1_page.py` after setting `NIGHTFALL_STAGE1_FLAG`.

The linked `briefing.jpg` is intentionally not included. Use a team-owned JPEG and embed the local Stage 2 payload as described in `../stage2-steganography/README.md`.

```bash
export NIGHTFALL_STAGE1_FLAG='REPLACE_WITH_YOUR_STAGE1_FLAG'
python3 scripts/generate_stage1_page.py
```

The generated page is placed in `build-private/stage1-osint/`.
