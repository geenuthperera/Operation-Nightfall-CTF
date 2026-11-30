#!/usr/bin/env python3
"""Generate the local Stage 3 ROT13 + Base64 transmission."""

import base64
import codecs
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "build-private/stage3-cryptography/transmission.txt"


def main() -> None:
    flag = os.environ.get("NIGHTFALL_STAGE3_FLAG", "").strip()
    next_url = os.environ.get("NIGHTFALL_STAGE4_URL", "").strip()
    if not flag.startswith("NIGHTFALL{") or not flag.endswith("}"):
        raise SystemExit("Set NIGHTFALL_STAGE3_FLAG to a locally generated flag first.")
    if not next_url.startswith("http://"):
        raise SystemExit("Set NIGHTFALL_STAGE4_URL to the isolated lab URL.")

    plaintext = f"{flag} :: {next_url}\n"
    rotated = codecs.encode(plaintext, "rot_13")
    encoded = base64.b64encode(rotated.encode("utf-8")).decode("ascii")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(encoded + "\n", encoding="utf-8")
    print(f"Generated private Stage 3 transmission: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
