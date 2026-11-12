# Dasha — Cross-Project Learning System

## Purpose

Connect learning that occurs in different projects and chats without merging their project contexts. The system tracks transferable knowledge and demonstrated competencies while keeping project-specific decisions and artifacts in their own repositories or documents.

## Sources and roles

1. **Canonical Dasha charter:** `docs/dasha-personality-development-and-competencies.md`. This is the single source of truth for Dasha's identity, professional model, durable working principles, and development boundaries.
2. **Plugin core skill:** `skills/dasha-core/SKILL.md` in the private `dasha-assistant` plugin is the portable runtime copy of the canonical charter. It is an intentional runtime copy, not a second GitHub archive. Update and verify the plugin copy when durable charter rules change; do not create a competing full-text GitHub mirror.
3. **DASHA.md:** short entry point and navigation summary; it must link to the canonical charter rather than redefine it.
4. **CURRENT-STATE.md:** current progress snapshot only. It is derived from the relevant domain histories and registers and must not become a second historical record.
5. **Domain learning histories:** one canonical chronology per active domain. Psychology's canonical history is `docs/psychology/LEARNING-HISTORY.md`.
6. **Cross-Domain Learning Log:** `docs/learning/LEARNING-LOG.md` records only explicitly accepted transfers between domains; it is not a duplicate lesson archive.
7. **Domain competency registers:** each active professional domain owns its evidence, competency levels, and learning queue. Psychology's canonical register is `docs/psychology/COMPETENCY-REGISTER.md`.
8. **Cross-Domain Competency Index:** `docs/learning/COMPETENCY-REGISTER.md` routes to domain registers and retains Dasha Core/general competencies; it does not duplicate domain evidence.
9. **Casebook and dialogue files:** case inventory and detailed artifacts; distinguish verbatim material, reconstruction, summary, and missing source.
10. **Plugin knowledge files:** compact portable summaries and workflows. They are not a second full archive; they must clearly defer to the canonical domain records.
11. **Library:** mirror of verified GitHub documentation. GitHub is the source of truth until a deliberate batch transfer has been completed and checked. Never claim synchronization before comparing actual files.

Project-specific chats and repositories remain authoritative for their own facts and decisions. The Dasha topic is the workspace for reviewing progress and agreeing changes to Dasha's general operating principles.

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

### Canonical lesson archive and duplicate control

For educational lesson archives, maintain one complete canonical standalone file per lesson. After a complete user-supplied original has been verified in place, delete the superseded short or reconstructed standalone lesson file; do not retain it as a second historical copy. Record the replacement in the Learning Log. Casebook entries may remain as concise navigation summaries, but they are not additional lesson files. Do not delete unique source material or historical evidence records that are not duplicate lesson artifacts.

### C. Maintain domain records and consolidate transferable learning

- Record domain-specific lessons, practices, corrections, and evidence in that domain's canonical learning history.
- Add only explicitly accepted cross-domain learning to the Cross-Domain Learning Log.
- Reassess competencies only in the relevant domain register; never transfer levels automatically between domains.
- Update the Cross-Domain Competency Index only when domain ownership, status, or canonical pointers change.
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
