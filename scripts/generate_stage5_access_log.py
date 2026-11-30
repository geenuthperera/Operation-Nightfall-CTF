#!/usr/bin/env python3
"""Generate a synthetic Stage 5 access log without publishing the flag."""

import base64
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "build-private/stage5/access.log"


def main() -> None:
    flag = os.environ.get("NIGHTFALL_STAGE5_FLAG", "").strip()
    if not flag.startswith("NIGHTFALL{") or not flag.endswith("}"):
        raise SystemExit("Set NIGHTFALL_STAGE5_FLAG to a locally generated flag first.")

    marker = base64.b64encode(flag.encode("utf-8")).decode("ascii")
    lines = [
        '192.0.2.20 - - [10/Oct/2026:08:55:01] "GET / HTTP/1.1" 200',
        '192.0.2.20 - - [10/Oct/2026:08:56:12] "GET /panel HTTP/1.1" 200',
        '198.51.100.8 - - [10/Oct/2026:03:22:41] "POST /panel HTTP/1.1" 200',
        f'198.51.100.8 - - [10/Oct/2026:03:22:55] "GET /?debug={marker} HTTP/1.1" 200',
        '192.0.2.44 - - [10/Oct/2026:10:15:02] "GET / HTTP/1.1" 200',
    ]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated private Stage 5 access log: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
