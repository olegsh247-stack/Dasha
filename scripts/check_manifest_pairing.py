#!/usr/bin/env python3
"""Require atomic updates to the Professional Learning System manifest."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

MANIFEST = "professional-learning-system/manifest.json"

def load_component_paths() -> dict[str, str]:
    return json.loads(Path("scripts/manifest_component_paths.json").read_text(encoding="utf-8"))

def main() -> int:
    base = os.environ.get("BASE_SHA", "").strip()
    head = os.environ.get("HEAD_SHA", "").strip()
    if not base or not head or set(base) == {"0"}:
        print("Manifest paired-update preflight skipped: no comparable base revision (workflow_dispatch or initial push).")
        return 0

    manifest = json.loads(Path(MANIFEST).read_text(encoding="utf-8"))
    components = manifest.get("components", {})
    component_paths = load_component_paths()
    if set(components) != set(component_paths):
        missing = sorted(set(component_paths) - set(components))
        extra = sorted(set(components) - set(component_paths))
        print(f"Manifest/component path map mismatch; missing={missing}, extra={extra}")
        return 1

    result = subprocess.run(
        ["git", "diff", "--name-only", base, head],
        check=True, capture_output=True, text=True,
    )
    changed = set(result.stdout.splitlines())
    changed_components = sorted(path for path in component_paths.values() if path in changed)
    if changed_components and MANIFEST not in changed:
        print("ERROR: manifest-managed files changed without an accompanying manifest update:")
        print("\n".join(f"  - {path}" for path in changed_components))
        print(f"Update {MANIFEST} in the same change set; the fingerprint validator will verify its values.")
        return 1

    if changed_components:
        print(f"Manifest paired-update check passed: {len(changed_components)} managed component(s) changed and {MANIFEST} is included.")
    else:
        print("Manifest paired-update check passed: no manifest-managed component changes in this revision range.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
