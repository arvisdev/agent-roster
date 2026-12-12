#!/usr/bin/env python3
"""Regenerate index-runtime.json from index.json (derived manager-only view).

Run from the repo root:  python3 tools/derive-index-runtime.py
index-runtime.json is a derived file — never edit it by hand.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
index = json.loads((ROOT / "index.json").read_text())

runtime = [a for a in index["agents"] if a.get("consumption") == "runtime"]
view = {
    "_note": (
        "DERIVED FILE — do not edit by hand; regenerate with "
        "python3 tools/derive-index-runtime.py (runtime consumption entries only). "
        "Manager-facing catalog for the ephemeral-agent-org orchestration layer."
    ),
    "agents": runtime,
}
(ROOT / "index-runtime.json").write_text(
    json.dumps(view, indent=2, ensure_ascii=False) + "\n"
)
print(f"index-runtime.json regenerated: {len(runtime)} runtime entries "
      f"(index.json total {len(index['agents'])})")
