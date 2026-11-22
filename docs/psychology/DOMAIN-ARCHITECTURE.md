# Psychology — Domain Architecture and Archive Contract

**Status:** Active independent professional domain under Dasha Core  
**Architecture baseline:** 1.2  
**Snapshot:** 2026-11-13  
**Snapshot scope:** This is a historical archive/Library snapshot from before the 2026-11-21 curriculum reclassification. The current approved classification is Модуль 1 (М01-01…М01-05), Module 2 (М02-01…М02-19), and Module 3 (М03-01…М03-33); the physical Library migration remains pending and must not be inferred from the target paths in `LIBRARY-STRUCTURE.md`.  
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
8. **Module 3 archive status** — `MODULE-III-ARCHIVE-STATUS.md`. Detailed per-session provenance and canonical-file status for MI-01…MI-33.
9. **Situational-thinking source inventory and recovery note** — `SITUATIONAL-THINKING-SOURCE-INVENTORY.md` and `SITUATIONAL-THINKING-LESSONS-06-07-ARCHIVE.md`; detailed source mapping for the former Module II-A block, now Module 2 lessons 7–19.
10. **README** — navigation only.
11. **Library** — read/use mirror, not an independent source of changes. GitHub remains canonical until a deliberate mirror update has been completed and read back.

As of the 2026-11-13 archive snapshot, the canonical lesson archive and six extracted domain records were present in `main`. PR #20 removed the 13 reconstructed MI duplicates; PR #21 added the six unique domain records and reconciled the cross-domain indexes. PR #18 remains closed without merge.

## 3. Complete program map

| Current classification | Scope and contents | Archive status |
|---|---|---|
| **Модуль 1 — активное слушание и профессиональная беседа** | Пять материалов: М01-01–М01-04 — четыре самостоятельных урока; М01-05 — полный пользовательский оригинал. Встроенные упражнения и итоговая контрольная практика не становятся отдельными материалами. | Полный оригинал и четыре самостоятельных урока присутствуют в GitHub и Library. |
| **Module 2 — психодинамика и ситуационное мышление** | Единая последовательность из 19 уроков: 1–6 — психодинамика личности; 7–19 — ситуационное мышление (бывший Module II-A, уроки 1–13). | Шесть оригиналов психодинамического блока и тринадцать оригиналов ситуационного блока сохранены в GitHub и Library. Содержание и происхождение не переписываются при объединении классификации. |
| **Module 3 — Motivational Interviewing** | М03-01…М03-33, завершённая 33-сессионная последовательность; MI-01…MI-33 остаются историческими идентификаторами исходных файлов. | Полные пользовательские оригиналы сохранены в GitHub и Library. MI-идентификаторы остаются стабильными. |
| **Investment-environment psychology** | Отдельная последовательность: вводный этап и Lessons 2–12; после неё отдельная Integration Practice 1. | Отдельные архивные файлы и ограничения происхождения описаны ниже; эта последовательность не перенумеровывается и не включается в Module 2 или Module 3. |

### 3.1. Numbering and provenance rules

- Module 2 is one 19-lesson curriculum. Lessons 1–6 retain the psychodynamics originals; lessons 7–19 are the former situational-thinking lessons 1–13.
- The old Module II-A / situational-thinking lesson 1–13 labels are retained only as historical source identifiers and in legacy filenames. They do not define a separate current module.
- Module 3 uses current curriculum identifiers М03-01…М03-33. Legacy MI-01…MI-33 remain in original filenames and provenance records only; use them as secondary cross-references, not current curriculum labels.
- Modules 1–3 use one identifier format: МXX-YY, with two-digit module and item numbers. Module 1 has five items; its complete original is М01-05.
- Investment-environment Lessons 2–12 and Integration Practice 1 remain a separate curriculum sequence.
- Integration Practice 1 does not occupy a numbered lesson.
- A historical source label may be preserved in provenance notes without implying that it is still a current curriculum classification.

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
5. The corrected canonical original was verified against GitHub in the pre-reclassification Library folder `/Dasha/psychology/Module I/`. The target folder name is now `/Dasha/psychology/Модуль 1/`; the physical Library folder rename remains pending until the GitHub change is accepted.
6. The pre-migration Library inventory (verified 2026-11-13) used four folders: `Module I`, `Module II`, `Module II-A`, and `Module III`. The target organization is three folders: `Модуль 1`, `Module 2`, and `Module 3`. Folder renaming and movement must be verified separately from this documentation update.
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
