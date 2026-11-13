# Psychology — Domain Architecture and Archive Contract

**Status:** Active independent professional domain under Dasha Core  
**Architecture baseline:** 1.2  
**Snapshot:** 2026-11-13  
**Canonical repository:** `olegsh247-stack/Dasha`  
**Archive extraction:** Six unique Psychology records from PR #18 were extracted selectively through PR #21, which is merged into `main`. PR #18 was closed without merge; its duplicate lesson paths and stale navigation were excluded.

## 1. Position in Dasha

Psychology is an independent professional domain of Dasha. It is active and equal in standing to Risk Management.

- **Dasha Core** owns identity, principles, ethics, general working standards, and cross-domain governance.
- **Psychology** owns its professional model, curriculum, cases, practices, source provenance, learning history, and competency evidence.
- **Risk Management** is a separate active professional direction. Its methods, sources, history, and competency evidence must be maintained separately; this Psychology archive does not create a placeholder or import Risk Management material.
- No Psychology method, case, rating, or competency level is automatically transferred to Risk Management, and vice versa.
- The shared cross-domain records contain only accepted transfers and navigation pointers; they are not alternative domain archives.

## 2. Source hierarchy inside Psychology

1. **Canonical Dasha charter** — `docs/dasha-personality-development-and-competencies.md`. Defines identity, ethics, professional boundaries, and the separation of active domains.
2. **This domain architecture** — defines the Psychology domain boundary, archive structure, program map, and preservation rules.
3. **Professional model** — `PROFESSIONAL-MODEL.md`. Defines the Psychology practice model, scope, methodology, ethics, and consultation workflow.
4. **Psychology Learning History** — `LEARNING-HISTORY.md`. The sole chronological record of the complete Psychology program, practices, corrections, provenance, and learning events.
5. **Psychology Competency Register** — `COMPETENCY-REGISTER.md`. The sole current record of Psychology competency levels, evidence, limitations, and the domain learning queue.
6. **Canonical lesson and practice files** — complete source artifacts, one canonical standalone file per lesson where a source file exists.
7. **Casebook** — `CASEBOOK-AND-DIALOGUE-ARCHIVE.md`. Navigation and provenance index only; never a replacement for lesson originals.
8. **Module III archive status** — `MODULE-III-ARCHIVE-STATUS.md`. Detailed per-session provenance and canonical-file status for MI-01…MI-33.
9. **Situational-thinking source inventory and recovery note** — `SITUATIONAL-THINKING-SOURCE-INVENTORY.md` and `SITUATIONAL-THINKING-LESSONS-06-07-ARCHIVE.md`; detailed source mapping for Module II-A only.
10. **README** — navigation only.
11. **Library** — read/use mirror, not an independent source of changes. GitHub remains canonical until a deliberate mirror update has been completed and read back.

The canonical lesson archive and six extracted domain records are now present in `main`. PR #20 removed the 13 reconstructed MI duplicates; PR #21 added the six unique domain records and reconciled the cross-domain indexes. PR #18 remains closed without merge.

## 3. Complete program map

| Sequence / block | Scope and contents | Archive status |
|---|---|---|
| **Module I — Active listening and professional conversation** | One complete 518-line user-supplied source. It contains four titled lessons (Lessons 1–4), embedded exercises, and a final control practice. | Complete source file in GitHub. The corrected canonical Library copy at `/Dasha/psychology/Module I/MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE-CORRECTED.txt` matches it exactly. The current recursive Library inventory contains this one canonical Module I source file; the former legacy duplicate paths are no longer present in the current Library tree. |
| **Module II — Psychodynamics of Personality** | Six lessons, including the integrated case in Lesson 6. Covers internal conflict, defenses, repeating scenarios, transference/countertransference, defensive maturity, and integrated formulation. | Six complete user-supplied originals in GitHub and six standalone Library mirrors. Lesson 6 was supplied twice with identical content and is stored once. |
| **Module II-A — Situational thinking** | Thirteen lessons on complex, ambiguous human and organizational situations. This is an independent applied block, not a continuation of Module II or Module III. | Thirteen complete user-supplied originals in GitHub and Library. Lesson 10 has a formatting-only blank-line difference. The former separate four-dialogue reconstructed practice file was removed from the standalone archive. ST-02 is an additional case, not a numbered lesson. |
| **Module III — Motivational Interviewing** | MI-01…MI-33, completed as a 33-session learning sequence. | One complete user-supplied original per session in GitHub and Library. Identified short/reconstructed standalone duplicates were removed. MI-33 was read back and matched exactly. MI-05 has table-boundary formatting differences without substantive text loss; MI-31 has a Library filename difference but matching content. |
| **Investment-environment psychology** | Introductory stage “Этап 1. Как устроен инвестиционный мир” and Lessons 2–12. Themes include investment roles, authority, decision pathways, money, power, status, narcissistic mechanisms, shame/guilt, rivalry, manipulation, pressure, fraud, and resilience. | Standalone GitHub files exist for Lessons 8–12. Lessons 8–10 preserve supplied teaching material, but their case/dialogue portions are fictional or reconstructed teaching simulations, not real-client transcripts. Lesson 11 provenance is unconfirmed. Lesson 12 is explicitly a reconstructed archival edition, not a verbatim transcript. The introductory stage and Lessons 2–7 have no standalone full-source files. Lesson 4's complete original was supplied in chat on 2026-11-04, but no standalone source file is present. Investment-sequence Library mirrors are absent. |
| **Integration Practice 1 — “The Price of Silence”** | A separate integrative investment-psychology practice after Lesson 12. It combines interviewing, authority/status, sustained stress, competing hypotheses, organizational context, and professional boundaries. | Standalone GitHub file exists. It is not investment Lesson 13. User feedback 10/10 is qualitative feedback only. |

### Numbering rules

- Module II-A Lessons 1–13, Module III MI-01…MI-33, and investment-environment Lessons 2–12 are separate sequences.
- A lesson number without its sequence name is ambiguous.
- Integration Practice 1 does not occupy the number of a lesson.
- Do not create a missing lesson number, renumber an existing source, or treat an additional case as a lesson.

## 4. Source provenance classes

Every standalone artifact and case reference must distinguish:

1. **Complete user-supplied original** — the full supplied source has been preserved and its identity checked.
2. **Original known to have been supplied, but not archived as a standalone file** — retain the date/title and mark the source gap; do not recreate it from notes.
3. **Reconstructed archival edition** — a complete educational reconstruction from surviving material, explicitly not a verbatim original or transcript.
4. **Teaching simulation** — a fictional or constructed case/dialogue; never present it as a real client record.
5. **Case summary / navigation entry** — an index pointer only, not a substitute for the full source.

A file's presence does not prove that it is a verbatim original. The current status of investment Lesson 11 and Lesson 12 must remain explicit until source verification is completed.

## 5. Canonical document ownership

| Artifact | Canonical responsibility |
|---|---|
| `PROFESSIONAL-MODEL.md` | Professional scope, methodology, ethics, and consultation workflow |
| `LEARNING-HISTORY.md` | Complete chronological Psychology history; all 87 historical entries preserved |
| `COMPETENCY-REGISTER.md` | Current Psychology competency evidence and domain-specific learning queue |
| `CASEBOOK-AND-DIALOGUE-ARCHIVE.md` | Navigation and provenance index only |
| `MODULE-III-ARCHIVE-STATUS.md` | MI-01…MI-33 source-by-source status |
| Individual lesson files | Full canonical source artifacts; one standalone file per lesson where available |
| `README.md` | Navigation, not a competing source of truth |
| `docs/learning/LEARNING-LOG.md` | Cross-domain transfers only; not Psychology's detailed history |
| `docs/learning/COMPETENCY-REGISTER.md` | Cross-domain index and Dasha Core/general competencies; not Psychology's detailed register |

## 6. Current archive and synchronization gaps

### Source recovery

1. The introductory investment-environment stage and Lessons 2–7 are described in the Learning History but lack standalone full-source files.
2. Lesson 4's full original was supplied in the 2026-11-04 conversation. The current archive does not contain the standalone original; it must not be reconstructed from the Psychology Learning History.
3. Lesson 11's standalone file has no confirmed provenance. Until the original source is located and compared, do not call it a verified user-supplied original.
4. Lesson 12's standalone file is a reconstructed archival edition. The Learning History records a provenance conflict: the 2026-11-04 entry says the full lesson was supplied in conversation, while the file is marked as reconstructed. The exact original must be recovered or the gap must remain open.

### Library synchronization

1. Investment-environment Lessons 8–12 and Integration Practice 1 have no standalone Library mirrors.
2. Library Learning Log v5.0 is a legacy pre-domain-split record; the canonical Psychology Learning History is v5.3 and has no Library mirror. They are not synchronized.
3. Library Competency Register remains v3.1; the canonical Psychology register is based on GitHub v3.3. They are not synchronized.
4. The Library Casebook contains unique historical material not present in the GitHub Casebook. Do not overwrite it wholesale; a controlled, content-preserving reconciliation is required.
5. The corrected canonical Module I copy matches GitHub and is now located at `/Dasha/psychology/Module I/MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE-CORRECTED.txt`. The current recursive Library inventory contains this canonical source; the former legacy duplicate paths are not present in the current Library tree.
6. The four module folders are grouped under `/Dasha/psychology/`: `Module I`, `Module II`, `Module II-A`, and `Module III`. Their placement was verified in the recursive Library inventory on 2026-11-13. This confirms folder organization only; it does not establish full content synchronization against GitHub.
7. The `/Dasha/psychology/lessons` and `/Dasha/psychology/dialogues` folders remain separate organizational areas and do not replace or contain the four canonical module folders.

### Non-substantive differences

- Module II-A Lesson 10: blank-line formatting difference.
- Module III MI-05: Markdown table-boundary formatting difference; substantive nonblank text matches.
- Module III MI-31: Library filename differs; content matches.
- MI-33: present in the current recursive Library inventory and confirmed by full readback; an earlier direct-list response showing 32 items was a listing inconsistency, not a missing lesson.

## 7. Preservation and change-control rules

- Maintain one canonical standalone file per lesson; remove superseded short/reconstructed standalone duplicates only after the complete canonical original has been verified.
- Do not delete unique history, source evidence, user corrections, or provenance records merely because they are not lesson files.
- The Casebook may summarize and link; it must not become a parallel lesson archive.
- Keep the full user-supplied text intact. Formatting normalization must not silently rewrite content.
- Keep user ratings as qualitative feedback. They do not establish independent supervision, MI fidelity, clinical qualification, real-client effectiveness, or competency promotion.
- Do not change competency levels as a side effect of archive cleanup.
- Do not mix Psychology and Risk Management materials, histories, methods, sources, ratings, or competency evidence.
- Do not declare the domain archive complete while any source-recovery or mirror gap above remains open.

## 8. Recovery order

1. Search for and recover the exact original source for the investment introductory stage and Lessons 2–7; begin with the known 2026-11-04 Lesson 4 source.
2. Resolve Lesson 11 provenance against the original conversation/source.
3. Recover the exact Lesson 12 original or preserve the reconstructed-edition status permanently if the source cannot be found.
4. Reconcile the Library Casebook without losing unique material.
5. Update the Library Learning History and Psychology Competency Register mirrors, then read them back and compare.
6. Import the six standalone investment-psychology files to Library only after the canonical GitHub files and provenance labels are verified.
7. Reconcile the two retained legacy Module I copies against the recursive Library inventory. Preserve them until exact locations and content differences are verified; then decide whether to archive or remove them. The corrected canonical copy remains the only active source.

For the exact ChatGPT Library paths and retrieval rules, see [Library folder map](LIBRARY-STRUCTURE.md). GitHub lesson paths in this repository remain unchanged; the Library folder move does not imply a GitHub repository migration.

**Completion criterion:** Psychology is structurally represented as an independent domain only when every sequence and practice has a canonical pointer, every artifact has an honest provenance label, every source gap is explicit, the full learning history is preserved, and Library synchronization is verified rather than assumed.
