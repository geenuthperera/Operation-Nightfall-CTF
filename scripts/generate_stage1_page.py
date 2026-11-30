#!/usr/bin/env python3
"""Generate the private Stage 1 page from its sanitized template."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "challenges/stage1-osint/index.html.template"
OUTPUT = ROOT / "build-private/stage1-osint/index.html"


def main() -> None:
    flag = os.environ.get("NIGHTFALL_STAGE1_FLAG", "").strip()
    if not flag.startswith("NIGHTFALL{") or not flag.endswith("}"):
        raise SystemExit("Set NIGHTFALL_STAGE1_FLAG to a locally generated flag first.")

    page = TEMPLATE.read_text(encoding="utf-8")
    if "__STAGE1_FLAG__" not in page:
        raise SystemExit("Template marker __STAGE1_FLAG__ was not found.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(page.replace("__STAGE1_FLAG__", flag), encoding="utf-8")
    print(f"Generated private Stage 1 page: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
