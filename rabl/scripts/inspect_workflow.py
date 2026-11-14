#!/usr/bin/env python3
"""Print an evidence-aware workflow-state summary for a RABL JSON record."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RABL_ROOT = Path(__file__).resolve().parents[1]
if str(RABL_ROOT) not in sys.path:
    sys.path.insert(0, str(RABL_ROOT))

from workflow_state import derive_workflow_state  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="RABL JSON evidence record")
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if not isinstance(record, dict):
        print("ERROR: record must be a JSON object", file=sys.stderr)
        return 1
    print(json.dumps(derive_workflow_state(record), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
