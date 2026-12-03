# -*- coding: utf-8 -*-
"""ממיר את קבצי האקסל לקבצי JSON (base64) שהאפליקציה מורידה דרך יכולת ההורדות. הרצה אחרי build_pro_files.py."""
import base64, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for src in sorted((ROOT / "files").rglob("*.xlsx")):
    rel = src.relative_to(ROOT / "files").with_suffix(".json")
    out = ROOT / "dl" / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"name": src.name, "b64": base64.b64encode(src.read_bytes()).decode()}))
    print(out.relative_to(ROOT))
