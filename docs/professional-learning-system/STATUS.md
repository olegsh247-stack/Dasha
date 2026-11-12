# Professional Learning System — Status

**Repository:** olegsh247-stack/Dasha  
**Canonical path:** docs/professional-learning-system/  
**Status:** operational architecture migrated via PR #11; complete source-content archive merged to main via PR #13; post-merge verification passed; no content-migration blocker remains for source retirement  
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
- The former standalone repository is a migration source only, not a permanent architecture dependency. Its discovered branch contents and PR diffs are preserved in `docs/archive/dasha-professional-source/`.
- No automatic synchronization is assumed.

## Quality and release

Migration to main completed on 2026-11-12 via PR #11 (merge commit 5ecb8167a41c95cf50d1a8115560339054737637). Manifest fingerprints match the Git tree; Markdown lint and Markdown link checks passed. Risk Management remains Draft. Source archive PR #13 merged to main; post-merge readback and both repository quality checks passed. The source repository can be retired without losing the discovered branch-tip file contents or PR diffs.

## Source archive and retirement

- Archive location: [Dasha_Professional source archive](../archive/dasha-professional-source/README.md).
- Captured: 9 branches, 214 file instances, 71 unique source blobs, all 16 PR descriptions and full diffs, plus commit metadata from two history pages per branch.
- Exact source branch commit/tree references and per-file Git blob SHAs are recorded in the archive manifest.
- PR #15 (withdrawn) and PR #16 (open/unmerged at capture) are preserved as historical, unapproved proposals. Neither is activated.
- Content archive verification on main: 214/214 source file paths present; 0 missing; 0 SHA mismatches. PR #13 merge commit: `9168321477138645e375cde7d8af2044be67be51`.
- Limitation: this is a content/history-metadata archive, not a byte-for-byte clone of Git objects, PR review discussions, workflow artifacts, repository settings or secrets.
