# Professional Learning System

**Status:** adopted into the unified Dasha repository; operational rules are maintained here.

## Purpose

Reusable architecture for launching and conducting deep, structured learning in any profession without repeatedly collecting known context. The system separates universal learning behavior from the subject matter and keeps the user's evidence separate from Dasha's.

## Unified architecture

1. **Dasha Core** — common identity, principles, methodology, quality and governance. The canonical Dasha profile remains at docs/dasha-personality-development-and-competencies.md.
2. **Cross-project learning rules** — docs/learning/LEARNING-SYSTEM.md.
3. **Professional Learning System** — this directory: universal Skill, startup prompt, profession template and progress protocol.
4. **Profession/domain modules** — separate directories under docs/professional-learning-system/professions/. Each module owns its curriculum, methods, sources, cases and detailed artifacts.
5. **Shared records** — the single Learning Log and Competency Register at docs/learning/. Do not create local duplicates.
6. **Domain archives** — psychology/MI and other learning archives remain in their own domain directories; keep their contents and numbering separate.

## Start a learning chat

Use [START-PROMPT.md](learning-system/START-PROMPT.md). Verify the current profession module, its status and progress records. If no approved module exists, draft one from [profession-template.md](learning-system/profession-template.md) and obtain approval before treating that curriculum as an approved module. The learning direction itself may already be active; direction status and module-approval status must be recorded separately.

## Governing documents

- [Core](core/README.md)
- [Knowledge & Evidence Governance](core/knowledge-and-evidence-governance.md)
- [Universal Skill](learning-system/SKILL.md)
- [Progress Protocol](learning-system/progress-protocol.md)
- [Profession template](learning-system/profession-template.md)
- [Universal Lesson Template](learning-system/lesson-template.md) — approved baseline for individual lessons across learning directions.
- [Manifest](manifest.json)

## Shared records

- [Learning Log](../learning/LEARNING-LOG.md) — chronological events and provenance.
- [Competency Register](../learning/COMPETENCY-REGISTER.md) — current evidence-based snapshot.

These shared records are authoritative. This subsystem does not create duplicate local learning-log or competency-register files.

## Status and synchronization

The authoritative status of each learning direction and module is maintained in [MODULE-REGISTRY.md](MODULE-REGISTRY.md) and in the relevant profession's own README. Direction status and module-approval status are separate.

## Synchronization and permissions

GitHub, chats, Library and plugins do not synchronize automatically. Every update must use an available authorized tool and be verified by readback. No production, destructive, publication or deployment action is implied by this learning architecture.
