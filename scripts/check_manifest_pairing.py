#!/usr/bin/env python3
"""Require atomic updates to the Professional Learning System manifest."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

MANIFEST = "professional-learning-system/manifest.json"

# Keep aligned with quality.yml's component_paths map.
COMPONENT_PATHS = {
    "core_readme": "professional-learning-system/core/README.md",
    "principles": "professional-learning-system/core/principles.md",
    "methodology": "professional-learning-system/core/methodology.md",
    "communication": "professional-learning-system/core/communication.md",
    "intellectual_development": "professional-learning-system/core/intellectual-development.md",
    "error_management": "professional-learning-system/core/error-management.md",
    "quality": "professional-learning-system/core/quality.md",
    "knowledge_management": "professional-learning-system/core/knowledge-management.md",
    "governance": "professional-learning-system/core/governance.md",
    "universal_learning_system": "professional-learning-system/README.md",
    "universal_skill": "professional-learning-system/learning-system/SKILL.md",
    "lesson_template": "professional-learning-system/learning-system/lesson-template.md",
    "startup_prompt": "professional-learning-system/learning-system/START-PROMPT.md",
    "profession_template": "professional-learning-system/learning-system/profession-template.md",
    "progress_protocol": "professional-learning-system/learning-system/progress-protocol.md",
    "risk_management_readme": "professional-learning-system/professions/risk-management/README.md",
    "risk_management_skill": "professional-learning-system/professions/risk-management/SKILL.md",
    "risk_management_curriculum": "professional-learning-system/professions/risk-management/curriculum.md",
    "risk_management_start_prompt": "professional-learning-system/professions/risk-management/START-PROMPT.md",
    "professions_index": "professional-learning-system/professions/README.md",
    "shared_learning_system": "learning/LEARNING-SYSTEM.md",
    "shared_learning_log": "learning/LEARNING-LOG.md",
    "shared_competency_register": "learning/COMPETENCY-REGISTER.md",
    "current_state": "continuity/CURRENT-STATE.md",
    "quality_workflow": ".github/workflows/quality.yml",
    "canonical_charter": "dasha-personality-development-and-competencies.md",
    "charter_mirror": "plugin-skills/dasha-personality-development-and-competencies.md",
}

def main() -> int:
    base = os.environ.get("BASE_SHA", "").strip()
    head = os.environ.get("HEAD_SHA", "").strip()
    if not base or not head or set(base) == {"0"}:
        print("Manifest paired-update preflight skipped: no comparable base revision (workflow_dispatch or initial push).")
        return 0

    manifest = json.loads(Path(MANIFEST).read_text(encoding="utf-8"))
    components = manifest.get("components", {})
    if set(components) != set(COMPONENT_PATHS):
        missing = sorted(set(COMPONENT_PATHS) - set(components))
        extra = sorted(set(components) - set(COMPONENT_PATHS))
        print(f"Manifest/component path map mismatch; missing={missing}, extra={extra}")
        return 1

    result = subprocess.run(
        ["git", "diff", "--name-only", base, head],
        check=True, capture_output=True, text=True,
    )
    changed = set(result.stdout.splitlines())
    changed_components = sorted(path for path in COMPONENT_PATHS.values() if path in changed)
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
