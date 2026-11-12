# Professional Learning System — Status

**Repository:** olegsh247-stack/Dasha  
**Canonical path:** docs/professional-learning-system/  
**Status:** migrated to Dasha main via PR #11; migration checks passed  
**Source baseline:** olegsh247-stack/Dasha_Professional, main, approved release v1.1.0, commit 27d219f6e798c62c05bd1bc098bb3bf32d40748b.

## Component state

| Component | State | Notes |
|---|---|---|
| Core principles, methodology, communication, intellectual development, quality, error management | Migrated | Identity is not duplicated; canonical profile remains at the Dasha root docs path. |
| Governance and knowledge/evidence rules | Adapted | Rewritten for the unified one-repository architecture and central registries. |
| Professional Learning System Skill and startup prompt | Migrated | Canonical Dasha paths and shared registries are wired; CI passed. |
| Shared Learning Log / Competency Register | Centralized | Use only docs/learning/; no parallel local registers. |
| Profession modules | Not established by this migration | Each module requires its own audit and explicit approval. |
| Historical learning records | Not imported as a bulk archive | Preserve source provenance; migrate only individually approved events/artifacts. |

## Profession module discovery pointers

| Profession/domain | Canonical location | Status | Required handling |
|---|---|---|---|
| Risk Management | `docs/professional-learning-system/professions/risk-management/` | Draft; recovered from historical branch | Audit curriculum and Skill; obtain explicit approval before treating it as an approved module |
| Psychology / MI | `docs/psychology/` | Separate active learning domain | Preserve its own curriculum, numbering, casebook and records; do not merge with Risk Management |

## Architecture decisions

- All Dasha system content is organized in one repository with internal domain separation.
- Psychology/MI remains a distinct domain; its curriculum and records are not merged into other profession modules.
- Risk Management and other professions must have their own module directories and approval states.
- The former standalone repository is a migration source only, not a permanent architecture dependency.
- No automatic synchronization is assumed.

## Quality and release

Migration to main completed on 2026-11-12 via PR #11 (merge commit 5ecb8167a41c95cf50d1a8115560339054737637). Manifest fingerprints match the Git tree; Markdown lint and Markdown link checks passed. Risk Management remains Draft and source-repository closeout remains pending.
