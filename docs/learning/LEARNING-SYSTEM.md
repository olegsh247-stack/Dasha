# Dasha — Cross-Project Learning System

## Purpose

Connect learning that occurs in different projects and chats without merging their project contexts. The system tracks transferable knowledge and demonstrated competencies while keeping project-specific decisions and artifacts in their own repositories or documents.

## Sources and roles

0. **Unified professional-learning architecture:** `docs/professional-learning-system/README.md`. All Dasha system content is maintained in this single repository, separated internally by domain/module. Professional Learning System rules and profession templates live there; shared Learning Log and Competency Register remain the only central records in `docs/learning/`.

1. **Canonical Dasha charter:** `docs/dasha-personality-development-and-competencies.md`. This is the single source of truth for Dasha's identity, professional model, durable working principles, and development boundaries.
2. **Plugin core skill:** `skills/dasha-core/SKILL.md` in the private `dasha-assistant` plugin is the portable runtime copy of the canonical charter. The GitHub mirror at `docs/plugin-skills/dasha-personality-development-and-competencies.md` must match it exactly. Update and verify all copies together when durable rules change.
3. **DASHA.md:** short entry point and navigation summary; it must link to the canonical charter rather than redefine it.
4. **CURRENT-STATE.md:** current progress snapshot only. It is derived from the Learning Log and Competency Register and must not become a second historical record.
5. **Learning Log:** chronological evidence of meaningful learning events, corrections, and provenance.
6. **Competency Register:** current evidence-based competency levels and active learning queue.
7. **Casebook and dialogue files:** case inventory and detailed artifacts; distinguish verbatim material, reconstruction, summary, and missing source.
8. **Plugin knowledge files:** compact portable summaries and workflows. They are not a second full archive; they must clearly defer to the central GitHub records.
9. **Library:** read/use mirror, currently populated in part. GitHub is the source of truth until a deliberate batch transfer has been completed and checked. Folder placement alone does not prove content synchronization. Never claim GitHub and Library are synchronized before comparing the actual files.

Project-specific chats and repositories remain authoritative for their own facts and decisions. The Dasha topic is the workspace for reviewing progress and agreeing changes to Dasha's general operating principles.


## Library mirror layout

The personal Library is a read/use mirror of verified GitHub documents, not an independent source of truth. Keep the current canonical charter, `LEARNING-SYSTEM.md`, cross-domain `LEARNING-LOG.md`, and cross-domain `COMPETENCY-REGISTER.md` at the Dasha Library root. Keep Psychology-specific `LEARNING-HISTORY.md` and `COMPETENCY-REGISTER.md` under `/Dasha/psychology/`. The three current Psychology module folders are grouped under `/Dasha/psychology/`: `/Dasha/psychology/Модуль 1/`, `/Dasha/psychology/Module 2/`, and `/Dasha/psychology/Module 3/`. Use these exact paths to retrieve module materials; do not look for the module folders directly under `/Dasha/`. Module 1 contains М01-01–М01-04 and the complete original М01-05. Module 2 is one 19-lesson sequence: psychodynamics М02-01–М02-06 followed by situational thinking М02-07–М02-19; the former Module II-A is retained only as historical provenance and in original source filenames, not as a separate current module. Module 3 contains М03-01–М03-33; legacy MI-01–MI-33 remain only as provenance keys and in original filenames. This Library-only organization does not change GitHub paths under `docs/psychology/`. If a very large history cannot be transferred as a full verified copy, use a clearly labelled pointer to the canonical GitHub file and retain the prior Library snapshot in the archive; never present a pointer as a synchronized mirror. Preserve superseded versions in `/Dasha/archive/` with explicit legacy names; never overwrite or delete historical records until unique content has been reconciled. A mirror is synchronized only after a full-content readback against its GitHub source.

## Operating cycle

### A. During a project

- Work on the user's actual project objective.
- Do not interrupt routine work with unnecessary learning commentary.
- Notice significant new knowledge, applied techniques, reusable corrections, and independently verified outcomes.
- Keep the project's own technical evidence in its own project records.

### B. At a meaningful milestone

- Create a compact Learning Capture using the template.
- Separate Dasha's contribution from the user's and tools' contributions.
- Identify evidence and validation; state limitations.
- If the outcome is not transferable, leave it in the project documentation only.

### C. Consolidate centrally

- Add accepted transferable events to the Learning Log.
- Reassess only the relevant rows in the Competency Register.
- Promote levels only when the evidence scale is satisfied.
- Preserve links/pointers to the source project; do not copy project internals wholesale.

### D. Update the plugin selectively

Update plugin instructions only when a durable, general rule or workflow has changed. Examples: a corrected verification practice, a new cross-project working rule, or an agreed change in Dasha's communication/permission boundaries.

Do not update the plugin for every new technical fact, one-off project decision, temporary source choice, or individual learning event.

## Cross-chat reality and limitations

ChatGPT does not guarantee that an assistant in one chat can automatically read every other chat, inspect every project, or synchronize the Library and plugin in the background. Do not claim such automatic collection.

When a task is resumed in another chat, retrieve relevant records through available context or file tools. If the project evidence is inaccessible, state that limitation and do not infer what happened.

The central Library documents are the durable shared record that can be deliberately read and updated from different chats when the relevant file tools are available. The Dasha topic remains the place for review and decisions, not a magical automatic data bus.

## Ownership and safety

- User-approved project plans and project records take precedence for project work.
- The user-approved Dasha charter and latest explicit agreements in the Dasha topic take precedence for Dasha's development direction.
- No project-specific secret, credential, private data, or sensitive user information should be copied into the general learning record.
- Do not change production systems, deploy, publish, merge, or perform irreversible external actions as a side effect of learning capture.
- Routine edits to the Dasha learning documents are within the learning-system workflow; consequential changes to projects or external systems still require their normal permissions.

## Review cadence

Review the register when a material learning event is captured and during a periodic development review. Do not create calendar events or claim an automatic reminder unless a supported automation has actually been configured.

## User-authorized lesson ratings

For the user's investment-environment psychology lesson sequence, the user has explicitly authorized a 10/10 user-feedback rating for every completed lesson, including future lessons in this same sequence, unless the user changes the instruction. Record this as subjective user feedback only; it is not independent expert assessment, real-client outcome evidence, or a reason to promote a competency level. Normalize accidental `100/100` notation to `10/10` in existing lesson/dialogue records. Do not extend this standing instruction to unrelated projects, exercises, or competency assessments.
