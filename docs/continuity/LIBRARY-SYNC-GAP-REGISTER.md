# Dasha — Library Synchronization Gap Register

**Date:** 2026-11-12 (Psychology domain separation and provenance reconciliation)  
**Purpose:** Exact, evidence-based list of differences between the Library records and the canonical domain-specific Psychology archive on GitHub PR #7 branch `docs/update-root-readme-landing-page`.

## Current verified state — 2026-11-12

This section supersedes earlier status statements below where they conflict. Earlier dated entries remain as historical audit records.

- **GitHub baseline:** `main` is `dd012ebae56cd6d40ce33041fd71fff322a200b0` at the 2026-11-12 check. PR #7 branch is 499 commits ahead / 17 behind, merge base `c56dfd7cd40f4ca5882cb9b841214d43522e6d86`; it remains open and unmerged. No merge has been performed.
- **Library inventory:** 78 files under `/Dasha/`; current counts: Module I — 2; Module II — 6; Module II-A — 13; Module III — 33; archive — 16; the separate Cyrillic `/Даша/` folder is absent. A second-pass exact-duplicate screen found one duplicate pair: the two Module I files (same 64,296-byte size and identical 35,021-character extracted text). The `(1)` copy remains because the Library mutation API classifies it as a Project attachment. The two 7,904-byte Learning Log snapshots differed only in the internal Version field (1.1 vs 1.2); the redundant `v1.2-initial` copy was moved to trash on 2026-11-12, retaining the canonical v1.2 snapshot. No other exact duplicate pair was found in the 78-file `/Dasha/` inventory.
- **Repository duplicate scan:** all 93 GitHub blobs on the current PR head were checked by blob SHA; no exact duplicate blobs remain after removing the redundant charter copy from `docs/plugin-skills/`. The plugin's external `skills/dasha-core/SKILL.md` remains an intentional runtime mirror.
- **Cross-folder Library image duplicate:** `/Даша: уютная технологичная мастерская.png` and `/Dasha/Photo/PHOTO_DASHA_3.png` were byte-for-byte identical (SHA-256 `fcee8f04a1050459125097eecce7d5501fd30abbfeff324d65d269935e41a569`). The root-level copy was moved to trash; the project-folder copy remains.
- **Module I:** both Library files in `/Dasha/Module I/` are exact copies of the 518-line original and the GitHub source. Deletion of the `(1)` copy was attempted after user approval but rejected because the file is treated as a Project attachment. Both copies remain; no source was lost.
- **Module II:** six complete originals remain in Library and GitHub main.
- **Module II-A:** all 13 complete originals remain in Library and the PR #7 branch. All 13 were compared: 12 match after normalizing the terminal newline; Lesson 10 differs only in blank-line formatting, with substantive text preserved.
- **Module III:** all 33 complete originals remain in Library and the PR #7 branch. The current Library folder listing returns 33 items. No short reconstructed standalone file is used as a substitute for a full original.
- **Psychology Learning History:** the complete 87-entry GitHub Learning Log v5.2 was moved to `docs/psychology/LEARNING-HISTORY.md` without dropping entries. The global `docs/learning/LEARNING-LOG.md` is now a cross-domain transfer index v1.0. Library `Dasha-Learning-Log.md` remains v5.0 and is a legacy pre-domain-split copy; no domain-specific Psychology mirror exists. Do not claim synchronization.
- **Psychology Competency Register:** Psychology evidence, queue, and v1.1–v3.2 history are now canonical in `docs/psychology/COMPETENCY-REGISTER.md` v3.2. The global `docs/learning/COMPETENCY-REGISTER.md` is a cross-domain index v1.0. Library `Dasha-Competency-Register.md` remains v3.1 and is a legacy pre-domain-split copy; no domain-specific Psychology mirror exists. No competency level changed.
- **Casebook:** GitHub Casebook is a link-only index of the 33 complete original MI lessons. The obsolete 300-line Library Casebook summary archive was moved to trash on 2026-11-12 after its unique verbatim fragments and 2026-11-03 archive-preservation decision were transferred into the Psychology Learning History; repeated case summaries were not copied.
- **Archive snapshots:** the two removed v1.3 snapshot paths were verified to have exactly the same blob content as their v1.4 counterparts. Their removal does not discard unique content.
- **Index and gap register:** current GitHub copies are authoritative on the PR branch. The stale Library copies of the Casebook, Archive Index, and Sync Gap Register were moved to trash on 2026-11-12 after their unique historical records were verified or transferred into GitHub.
- **Plugin:** version 0.3.11; both manifests agree. The core skill remains v2 and matches `main` v2; it has not yet been updated to the proposed PR-branch charter v3.
- **Scope alignment:** the approved risk-management direction is now reflected in proposed charter v3 on PR #7 as a separate track alongside psychology. `main` remains on charter v2 until PR merge; the legacy Library v1 charter has been moved to `/Dasha/archive/dasha-personality-development-and-competencies-v1-legacy.md` and the plugin core skill remains v2. These mirrors are not yet synchronized to v3.
- **Cleanup status:** all 15 targeted reconstruction/summary paths are absent from the current PR branch; the current net comparison against `main` records six removed standalone MI dialogue files, while other targeted paths had already been superseded or were absent from the PR base. The separate reconstructed-practice link was removed from the Psychology README. The 33 canonical MI originals were fetched individually and have distinct Git blob SHAs. The Library Casebook, Archive Index, and Sync Gap Register service copies were moved to trash; one exact Module I duplicate remains blocked by Project-attachment restrictions. Remaining Library service copies and the v5.0 Learning Log require supported mutation before they can be reconciled or retired.

## Current cross-module archive status — 2026-11-11

- **Module I:** the complete 518-line user-supplied original is archived in GitHub at `docs/psychology/lessons/MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE.txt`. At the time of the 2026-11-11 check, the source was found at `/Даша/Вставленный текст(1).txt`; that separate folder was later removed by the user. Both records under `/Dasha/Module I/` were verified against the same original. The two `/Dasha/Module I/` records are exact duplicates; the `(1)` copy could not be moved because the Library API classified it as a Project attachment.
- **Module II:** all six complete user-supplied original lessons are archived on GitHub `main` and now mirrored as full standalone files in Library at `/Dasha/Module II/`.
- **Module II-A:** all 13 complete user-supplied original lessons are present in GitHub and Library, with all 13 canonical files now in `/Dasha/Module II-A/`. Formatted Lessons 9 and 11 match the GitHub PR #7 branch files exactly. The user removed both old Project-linked attachments; neither legacy record is present in the current Library inventory. PR #7 is still open and not merged to `main`. The separate four-dialogue practice block is reconstructed; ST-02 is an additional case, not a numbered lesson. Lesson 13 was also previously aligned to the full Library original and verified exact.
- **Module III:** all 33 complete user-supplied original lessons are present in GitHub and Library, with exactly one standalone canonical file per session. All former reconstructed standalone MI dialogue copies have been deleted from the PR branch. The obsolete MI-32 short copy remains deleted. No short record is treated as a canonical lesson. Casebook entries are navigation summaries, not duplicate lessons.
- **Investment-environment psychology:** standalone GitHub files exist for Lessons 8–12 and Integration Practice 1. Lessons 8–10 preserve supplied teaching material with simulated/reconstructed case-dialogue sections; Lesson 11 provenance is unconfirmed; Lesson 12 is a reconstructed archival edition. The opening item and Lessons 2–7 remain in the Psychology Learning History but are not archived as standalone full files. For Lesson 4, the full user message was supplied in the 2026-11-04 chat, but commit `8cc5668` changed only the Learning Log (+17/-1), not a standalone lesson file; the current archive has no retrievable full source file. Do not reconstruct; request the original again. The Library does not yet contain standalone copies of Lessons 8–12 or Integration Practice 1.
- **Competency evidence:** situational-thinking archive coverage is 13/13 originals; Module III is 33/33 originals. No competency level was changed by this archive audit. Training completion and source preservation do not establish independent practice, clinical qualification, or external supervision.

The sections below preserve dated synchronization history. Where an older entry says that a superseded short lesson copy was retained, that describes the state at that date only; the current state is the deletion recorded above. The Lesson 13 formatting discrepancy recorded on 2026-11-10 was resolved on 2026-11-11 by aligning GitHub to the full Library original and verifying exact text parity.

## 1. Learning Log

Library file: `Dasha-Learning-Log.md`, Version 5.0, 1,295 lines (full local file snapshot).  
GitHub file: `docs/learning/LEARNING-LOG.md`, Version 5.0, 1,323 lines. The files are not byte-identical; the Library master preserves Library-only reconciliation history and still requires a line-level reconciliation against the current GitHub master.

The Library copy contains five Library-only reconciliation records that must be preserved. The following 16 entries were absent from the main Library Log v3.3 file; they have now been merged verbatim into the v3.4 master. The exact transfer delta is retained in `/Dasha/archive/`:

1. 2026-11-04 — Lesson 8: shame, guilt, and fear of status loss
2. 2026-11-04 — Lesson 8 expanded with second case: return of a valued employee after a personal crisis
3. 2026-11-04 — Lesson 9: envy, rivalry, and competition between leaders
4. 2026-11-04 — Lesson 10: manipulation and hidden struggles for influence
5. 2026-11-04 — Lesson 11: psychological pressure, coercion, and financial fraud
6. 2026-11-04 — Lesson 12: psychological resilience of leaders and investors
7. 2026-11-04 — Integration practice 1: “The Price of Silence”
8. 2026-11-04 — Module II: psychodynamics of personality, archive reconciliation
9. 2026-11-04 — Module II: original Lessons 1–2 recovered and archived
10. 2026-11-04 — Module II archive: final verification
11. 2026-11-04 — Module II archive merged to main
12. 2026-11-04 — Situational thinking: immediate archive of Lessons 1, 2, 4 and four-dialogue practice
13. 2026-11-04 — Situational thinking, Lesson 5 archived immediately
14. 2026-11-04 — Situational thinking Lesson 3: distorted memory and intentional omission archived
15. 2026-11-04 — Situational thinking Lesson 8: incompatible versions of one event archived
16. 2026-11-04 — Repository archive audit, duplicate cleanup, and status reconciliation

The five Library-only records were retained in the v3.4 master:
- Module III completed: Motivational Interviewing, MI-1…MI-33
- Library reconciliation: investment Lessons 8–12 and integration practice
- Module II archive reconciliation and completion
- Situational-thinking archive: source coverage and immediate lesson capture
- Repository archive audit and Library synchronization baseline

**Closed:** All 16 GitHub-only entries were compared against GitHub and merged into the single Library master v3.4. The five Library-only records were retained. The pre-merge v3.3 snapshot and exact transfer delta are preserved in `/Dasha/archive/`.

## 2. Competency Register

Library file: `Dasha-Competency-Register.md`, Version 3.1, 124 lines.  
GitHub file: `docs/learning/COMPETENCY-REGISTER.md`, Version 3.1, 124 lines. Exact text comparison after trimming the terminal newline now passes; the Library mirror is aligned.

The competency matrix and active learning queue match in substance. No competency levels need changing. The main Library change history was missing three GitHub updates; they have now been merged verbatim into the v2.7 master. The exact transfer delta is retained in `/Dasha/archive/`:

1. 2026-11-04 — v2.5: corrected active queue; MI-1…MI-33 completed; investment-environment psychology recorded through Lesson 10; psychology-only active focus; Engineering and UX/UI/design deferred.
2. 2026-11-04 — v2.4: MI-18–MI-22 qualitative reviews, with MI-19 and MI-20 explicitly unrated; no competency-level changes.
3. 2026-11-03 — later v2.3 record: MI Lessons 8 and 9 rated 10/10; psychology-only queue and deferred Engineering/UX/UI direction recorded.

**Closed:** All three missing historical updates were merged into the single Library master v2.7. The competency matrix, active queue, and levels remain unchanged. The pre-merge v2.6 snapshot and exact history delta are preserved in `/Dasha/archive/`.

## 3. Learning System and charter

- `LEARNING-SYSTEM.md` was added to `/Dasha` from the current GitHub version. The text matches; the only detected difference is a terminal newline.
- The canonical Dasha charter remains at the Library root. One exact duplicate was moved to `/Dasha/archive`; no copy was deleted.
- The plugin core skill was previously checked against the GitHub charter and found identical.

**Historical source correction (2026-11-11; folder later removed):** The Module I original was found at `/Даша/Вставленный текст(1).txt`, copied verbatim into GitHub `docs/psychology/lessons/MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE.txt`, and verified as 518 lines with identical text. The user later removed the separate Cyrillic folder; the two exact copies in `/Dasha/Module I/` remain. Two records under `/Dasha/Module I/` were also read and compared: both are exact 35,021-character copies. The `(1)` copy is a redundant record, but its move was rejected as a Project attachment mutation; both files remain untouched.

## 4. Casebook and lesson archive

- Historical note (superseded 2026-11-12): the Library Casebook once contained older concise case-summary prose and unique historical fragments. The Library copy was moved to trash only after its unique verbatim fragments and archive-preservation decision were transferred into the GitHub Learning Log. The GitHub Casebook is now a link-only index; no active Library Casebook copy remains.
- `Dasha-Archive-Index.md` provides Library navigation and links to the standalone GitHub sources.
- Standalone lesson coverage is now: Module II Lessons 1–6 mirrored in `/Dasha/Module II/`; Module II-A Lessons 1–13 mirrored in `/Dasha/Module II-A/` (both legacy Project-linked Lesson 9 and Lesson 11 attachments were subsequently removed by the user); Module III MI-01…MI-33 mirrored and MI-33 verified by full readback. Module I is archived in GitHub and has identical Library copies in `/Dasha/Module I/`; the separate Cyrillic `/Даша/` source folder was subsequently removed by the user. Investment-environment Lessons 8–12 and Integration Practice 1 are in GitHub but not yet mirrored; the opening item and Lessons 2–7 are not yet archived as standalone full-source files. The Casebook remains an index and provenance record, not a complete verbatim transcript export.
- The former `/Даша/Вставленный текст(1).txt` source was mapped and verified as the complete Module I original before the user removed that folder. Other generic Library filenames such as `Вставленный текст*.txt` remain untouched until their contents and provenance are individually mapped.

## 5. Verification rule

The former central Learning Log and Competency Register are now domain-separated on the PR #7 branch. The legacy Library v5.0/v3.1 copies are not synchronized with the new domain files. The Psychology Learning History and Psychology Competency Register have no Library mirrors yet. Preserve historical versions and provenance; never silently overwrite unique Library material.

## 6. Module III / MI-11 — 2026-11-08

- The full user-supplied MI-11 original is now archived in `/Dasha/Module III/MI-11-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The GitHub reconstruction `MI-11-career-growth-without-management.md` is superseded and removed; there is one canonical lesson source.
- The Library Casebook, Learning Log v4.3, and Archive Index were updated to point to the full original. The Library Learning Log retains its existing history and Library-only records.
- The source's “rating pending” statement is preserved verbatim. The separate pre-existing 10/10 user-feedback record dated 2026-11-03 is not inserted into the original.
- No Competency Register change. No main-branch merge or PR.

## 7. Module III / MI-12 — 2026-11-08

- The full user-supplied MI-12 original is now archived in `/Dasha/Module III/MI-12-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The shorter GitHub reconstruction `MI-12-speaking-up-after-public-mistake.md` is superseded and removed; the Casebook and Learning Log point to the one canonical full source.
- The original text is preserved unchanged; the Edmondson (1999) research note is appended as a separate section.
- The original contains no numeric rating. The separate pre-existing 10/10 user-feedback record dated 2026-11-03 is retained outside the original.
- No Competency Register change. No main-branch merge or PR.

## 8. Module III / MI-13 — 2026-11-08

- The complete user-supplied MI-13 original is archived in `/Dasha/Module III/MI-13-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The previous shorter GitHub reconstruction `MI-13-leaving-without-abandoning-the-team.md` is superseded and removed; the Casebook and Learning Log point to the one canonical full source.
- The original wording is preserved; a separate research note is appended on workload, turnover intention, and role stressors.
- The original contains no numeric rating. The standing 10/10 user-feedback convention is recorded outside the source as qualitative feedback.
- The Library Casebook, Learning Log v4.5, and Archive Index have been updated. No Competency Register change. No main-branch merge or PR.



## 9. Module III / MI-14 — 2026-11-08

- The complete user-supplied MI-14 original is archived in `/Dasha/Module III/MI-14-salary-review-and-gratitude.md`.
- The earlier reconstructed English GitHub dialogue has been replaced in place by the complete Russian original; the Casebook and Learning Log point to the one canonical source.
- The original wording is preserved. Research notes are appended separately and distinguish gratitude from felt obligation while stating the limits of workplace research.
- The separate 10/10 user evaluation is retained as qualitative feedback outside the original.
- The Library Casebook, Learning Log v4.6, and Archive Index are updated. No Competency Register change. No main-branch merge or PR.


## 10. Module III / MI-15 — 2026-11-08

- The complete user-supplied MI-15 original, “Мне предлагают повышение, но я не уверен, что справлюсь”, is present at `/Dasha/Module III/MI-15-promotion-and-readiness.md`. It supersedes the earlier reconstructed version; there is one canonical lesson source.
- The original wording is preserved. Research notes are appended separately and distinguish leader-role transition, role ambiguity, and role clarity from any conclusion about Сергей's individual readiness.
- The Casebook has one MI-15 entry. The Learning Log is v4.7 and contains one MI-15 record. The Archive Index now points to MI-15 and records the updated Learning Log version.
- The separate pre-existing 10/10 user evaluation is retained as qualitative feedback outside the original.
- No Competency Register change. No main-branch merge or PR.


## 11. Module III / MI-16 — 2026-11-08

- The complete user-supplied MI-16 original, “Я должен терпеть такое обращение от клиента?”, is archived at `/Dasha/Module III/MI-16-client-abuse-and-boundaries.md`. It supersedes the earlier concise reconstructed case record; there is one canonical lesson source.
- The original wording is preserved. A separate research note covers customer mistreatment and supervisory context and does not diagnose Анна or establish individual causality.
- The Casebook contains one MI-16 entry. The Learning Log is v4.8 and contains one MI-16 record. The Archive Index records the updated version and MI-01–MI-16 full-original coverage.
- The user explicitly rated the lesson maximum / 10/10; this is qualitative feedback, not independent supervision or competency assessment.
- No Competency Register change. No main-branch merge or PR.



## 12. Module III / MI-17 — 2026-11-08

- The complete user-supplied MI-17 original is archived in `/Dasha/Module III/MI-17-control-responsibility-fear-of-letting-go.md`.
- The previous concise reconstructed MI-17 record is superseded in place; there is one canonical full lesson source, not a second active copy.
- The original wording is preserved; the research and method note is appended as a separate section.
- The Casebook contains one MI-17 entry. The Learning Log is v5.0 and contains the original MI-17 record plus a separate follow-up learning entry. The Archive Index points to the full source and current log version.
- The follow-up records the user’s three-level formulation (organizational conditions, psychological mechanisms, and reciprocal influence) and the MI boundary: evoke the client’s own ambivalence and reasons for change, not a consultant-preferred management decision.
- The separate 10/10 user evaluation is recorded as qualitative feedback, not independent supervision or competency assessment.
- No Competency Register change. No main-branch merge or PR.


## 13. Module III / MI-17 — GitHub branch verification (2026-11-08)

- The full canonical MI-17 source and Casebook are present on GitHub branch `docs/restore-module-iii-archive-2026-11-06-current`; both were fetched back and matched their Library copies exactly.
- The GitHub Learning Log is version 5.0 and records the complete MI-17 lesson and the user's follow-up correction: organizational conditions, psychological mechanisms, reciprocal influence, and the MI boundary against covertly steering the client.
- The GitHub Module III Archive Status no longer describes MI-17 as reconstructed or missing its original; the Psychology README links to the full source.
- The Library Archive Index and Sync Gap Register were updated to record this verification. No merge to `main` and no PR.


## 14. Module III / MI-18 — 2026-11-08

- The complete user-supplied original MI-18 is archived in `/Dasha/Module III/MI-18-control-status-indispensability.md`.
- The prior concise reconstructed MI-18 record is superseded; there is one canonical full lesson source.
- The complete consultation and self-review are preserved, including the user's 10/10 qualitative feedback and the decision not to promote the competency level.
- The Casebook and Learning Log point to the full original. The GitHub branch copy was updated and fetched back for comparison.
- No PR or merge to `main`.


## 15. Module III / MI-19 — canonical-source reconciliation (2026-11-08)

- **Canonical source:** The complete user-supplied original `MI-19-when-change-seems-impossible.md` is the sole active MI-19 lesson in GitHub and `/Dasha/Module III/MI-19-when-change-seems-impossible.md` is the sole standalone MI-19 lesson in the Library Module III folder.
- **Historical reconstruction — corrected 2026-11-11:** GitHub file `docs/psychology/dialogues/MI-19-initiative-after-blocked-proposals.md` was deleted on 2026-11-10 after the full canonical original was verified. The historical Learning Log entry records that a short reconstruction once existed; it does not indicate that a second standalone lesson file is retained.
- **Navigation and status:** The Casebook is now a link-only index of full originals. The Learning Log retains historical training chronology, but no reconstructed standalone lesson files remain. The Psychology README already links to the canonical full original.
- **Duplicate check:** The Library `/Dasha/Module III/` listing contains one MI-19 standalone lesson file. No second standalone MI-19 lesson copy remains in GitHub or Library. Historical log text is provenance only, not a retained lesson file.
- **Competencies:** No Competency Register change; no numeric user rating is inferred.
- **Change control:** Work is limited to branch `docs/restore-module-iii-archive-2026-11-06-current` and the corresponding personal Library records. No `main` update, PR, or merge.


## 7. Module III / MI-20 — 2026-11-08

- **Canonical source:** `/Dasha/Module III/MI-20-cumulative-strain-and-portfolio-leadership.md` contains the complete user-supplied original lesson, full consultation simulation, and professional self-review.
- **GitHub:** `docs/psychology/dialogues/MI-20-cumulative-strain-and-portfolio-leadership.md` on branch `docs/restore-module-iii-archive-2026-11-06-current` contains the matching full original.
- **Superseded record:** The former concise reconstructed standalone MI-20 file was deleted from the PR #7 branch on 2026-11-12. The historical Learning Log entry records its former existence; no separate reconstructed file is retained.
- **Indexes:** Casebook, Learning Log, Archive Index, and this register now identify the full original as canonical. Module III Archive Status is updated in GitHub.
- **Verification:** One active standalone MI-20 lesson in the Library Module III folder; no MI-20 duplicate in `/Dasha/archive/duplicate-source-copies/` or `/Dasha/psychology/dialogues/`.
- **Competencies:** No Competency Register change. 10/10 is qualitative user feedback only, not independent supervision or competency evidence.
- **Change control:** Updates are limited to branch `docs/restore-module-iii-archive-2026-11-06-current` and corresponding personal Library records. No `main` update, PR, or merge.


## 8. Module III / MI-21 — 2026-11-08

- **Canonical source:** `/Dasha/Module III/MI-21-high-performance-and-team-silence.md` contains the complete user-supplied original lesson, full consultation simulation, and professional self-review.
- **GitHub:** `docs/psychology/dialogues/MI-21-high-performance-and-team-silence.md` on branch `docs/restore-module-iii-archive-2026-11-06-current` contains the matching full original.
- **Superseded record:** The former concise reconstructed standalone MI-21 file was deleted from the PR #7 branch on 2026-11-12. The historical Learning Log entry records its former existence; no separate reconstructed file is retained.
- **Indexes:** Casebook, Learning Log, Archive Index, and this register identify the full original as canonical. Module III Archive Status and Psychology README are updated in GitHub.
- **Verification:** One active standalone MI-21 lesson in the Library Module III folder; no MI-21 duplicate in `/Dasha/archive/duplicate-source-copies/` or `/Dasha/psychology/dialogues/`.
- **Competencies:** No Competency Register change. 10/10 is qualitative user feedback only, not independent supervision or competency evidence.
- **Change control:** Updates are limited to branch `docs/restore-module-iii-archive-2026-11-06-current` and corresponding personal Library records. No `main` update, PR, or merge.


## 9. Module III / MI-22 — canonical-source synchronization (2026-11-08)

- **Canonical source:** `/Dasha/Module III/MI-22-psychological-language-as-pressure.md` contains the full user-supplied original lesson, consultation simulation, self-review, and competency assessment.
- **GitHub:** `docs/psychology/dialogues/MI-22-psychological-language-as-pressure.md` on branch `docs/restore-module-iii-archive-2026-11-06-current` contains the matching full original.
- **Index reconciliation:** Casebook, Learning Log, and Archive Index now identify the full original as canonical. The concise Casebook entry is an index summary only.
- **Verification:** One active standalone MI-22 lesson exists in the Library `/Dasha/Module III/` folder.
- **Summary-document synchronization (2026-11-09):** Library Casebook, Learning Log, Archive Index, and this Sync Gap Register have all been reconciled with the canonical MI-22 record and re-uploaded. The prior upload throttle had cleared.
- **Final check:** GitHub and Library canonical MI-22 texts match exactly (14,327 characters); exactly one active standalone MI-22 file exists in the Library Module III folder. No outstanding MI-22 Library synchronization gap remains.
- **Competencies:** No Competency Register change. 10/10 is qualitative user feedback only, not independent supervision or competency evidence.
- **Change control:** Updates are limited to the existing archive branch and corresponding personal Library records. No `main` update, PR, or merge.


## 2026-11-09 — MI-23 canonical-source synchronization

- Complete user-supplied MI-23 original received and preserved as `/Dasha/Module III/MI-23-price-of-change-when-system-resists.md`.
- GitHub canonical path: `docs/psychology/dialogues/MI-23-price-of-change-when-system-resists.md` on branch `docs/restore-module-iii-archive-2026-11-06-current`.
- The duplicate reconstructed file `MI-23-organizational-resistance-and-responsibility-without-authority.md` has been deleted from GitHub. The complete user-supplied original is the only standalone MI-23 lesson source.
- Casebook, Learning Log, Archive Index, and this register now identify the complete original as canonical.
- User feedback: 10/10, qualitative only; no Competency Register change.
- GitHub and Library exact-match verification was completed after read-back on 2026-11-09; one active standalone MI-23 file remains in the Library Module III folder.


## 2026-11-09 — Module III / MI-24 canonical-source restoration

- **Canonical source:** The complete user-supplied original `MI-24-leader-as-team-decision-bottleneck.md` is the sole active standalone MI-24 lesson in `/Dasha/Module III/` and the matching GitHub path on branch `docs/restore-module-iii-archive-2026-11-06-current`.
- **Reconstruction handling:** The previous concise reconstructed GitHub record was replaced in place by the full original. No separate duplicate standalone lesson file was retained or created. The two generic uploaded source attachments are source uploads outside the Module III canonical lesson folder, not duplicate lesson records.
- **Indexes:** Casebook, Learning Log, Archive Index, Module III Archive Status, and Psychology README point to the complete original.
- **User feedback:** 10/10, qualitative only; no Competency Register change.
- **Verification:** Pending exact GitHub/Library read-back comparison and one-file check.
- **Change control:** No `main` update, PR, or merge.

## 16. Module III / MI-25 — 2026-11-09

- **Canonical lesson:** The complete user-supplied original is present in `/Dasha/Module III/MI-25-autonomy-dissent-hidden-managerial-consequences.md` and in GitHub branch `docs/restore-module-iii-archive-2026-11-06-current` at `docs/psychology/dialogues/MI-25-autonomy-dissent-hidden-managerial-consequences.md`.
- **Duplicate control:** The previous concise reconstructed GitHub file was replaced in place. The Library Module III folder contains one standalone MI-25 lesson file. No second standalone lesson copy is retained.
- **Navigation:** The Casebook, Learning Log, Archive Index, Module III Archive Status, and Psychology README have been updated to identify the full original.
- **Competencies:** Existing 10/10 qualitative feedback retained; no Competency Register change.
- **Change control:** Documentation-only update on the existing working branch and personal Library. No `main` update, PR, merge, or deployment.


## 2026-11-09 — Module III / MI-26 synchronization

- GitHub canonical file replaced in place on branch `docs/restore-module-iii-archive-2026-11-06-current`: `docs/psychology/dialogues/MI-26-family-succession-loyalty-and-boundaries.md`.
- Library canonical file created at `/Dasha/Module III/MI-26-family-succession-loyalty-and-boundaries.md`.
- The former English reconstructed standalone file is no longer the canonical content; no additional standalone file was created.
- Both archives contain a Russian structured record based on the lesson content accessible for this recovery. It is explicitly not described as a verbatim transcript.
- Casebook and Learning Log updated. GitHub Module III Archive Status and README updated. Archive Index and Sync Gap Register record this synchronization.
- This entry described the provisional reconstructed version and is superseded by the source correction below. Do not use its former limitation statement as current status.


## 2026-11-09 — MI-26 Library source correction and final verification

- **Correction to the earlier provisional note:** the complete user-supplied MI-26 original was recoverable from the current conversation and has replaced the reconstructed Library version. The previous statement that the exact original wording was unavailable is obsolete.
- **Canonical source:** `docs/psychology/dialogues/MI-26-family-succession-loyalty-and-boundaries.md` on branch `docs/restore-module-iii-archive-2026-11-06-current`; Library mirror `/Dasha/Module III/MI-26-family-succession-loyalty-and-boundaries.md`.
- **Read-back:** the Library copy contains all four original sections and the MI-27 next-practice direction. The Module III folder contains exactly one standalone MI-26 file.
- **Metadata mirrors:** Casebook, Learning Log, Archive Index, and this Sync Gap Register now record MI-26 as the complete user-supplied original, not a reconstruction.
- **Competencies/change control:** no competency-level promotion; no `main` update, PR, or merge.


## 2026-11-09 — MI-27: синхронизация закрыта

- **Канонический файл GitHub:** `docs/psychology/dialogues/MI-27-independent-judgment-family-capital-conflicts.md` на рабочей ветке `docs/restore-module-iii-archive-2026-11-06-current`.
- **Канонический файл Library:** `/Dasha/Module III/MI-27-independent-judgment-family-capital-conflicts.md`.
- **Полнота:** сохранён полный пользовательский оригинал: исходная ситуация, консультационный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков и заключение с направлением следующей практики.
- **Индексы:** Casebook заменён в прежнем месте с реконструированной англоязычной записью на русское описание полного оригинала; Learning Log дополнен записью о восстановлении; Archive Index и Sync Gap Register дополнены MI-27.
- **Проверка:** после загрузки выполнено контрольное чтение Casebook, Learning Log, Archive Index и Sync Gap Register; записи MI-27 присутствуют, документы читаются полностью. В `/Dasha/Module III` найден ровно один самостоятельный файл MI-27. Полный канонический файл Library прочитан: 282 строки, без продолжения/обрезки.
- **Компетенции и контроль изменений:** пользовательская оценка 10/10 — качественная обратная связь, не сертификация; повышения компетенций нет. `main`, PR, merge и deployment не затрагивались.


## 2026-11-09 — MI-28: синхронизация архива закрыта

- **Канонический файл GitHub:** `docs/psychology/dialogues/MI-28-family-system-conflict-family-office-governance.md` на рабочей ветке `docs/restore-module-iii-archive-2026-11-06-current`.
- **Канонический файл Library:** `/Dasha/Module III/MI-28-family-system-conflict-family-office-governance.md`.
- **Полнота:** сохранены исходная ситуация, полный диалог, саморазбор, факты/гипотезы/неизвестное, оценка навыков, главный вывод и направление MI-29.
- **Индексы:** Casebook, Learning Log и Archive Index дополнены записью MI-28.
- **Проверка:** контрольное чтение выполнено после загрузки: канонический файл Library содержит 298 строк и завершается полным заключительным абзацем; GitHub содержит 299 строк (дополнительный завершающий перевод строки). Casebook, Learning Log и Archive Index повторно прочитаны; записи MI-28 присутствуют. В `/Dasha/Module III` найден ровно один самостоятельный файл MI-28.
- **Компетенции и границы:** повышения компетенций нет, Competency Register не менялся; `main`, PR, merge и deployment не затрагивались.

## 2026-11-10 — MI-30: синхронизация архива

- **Канонический файл GitHub:** `docs/psychology/dialogues/MI-30-family-business-sale-legacy-stakeholders.md` на ветке `docs/restore-module-iii-archive-2026-11-06-current`.
- **Канонический файл Library:** `/Dasha/Module III/MI-30-family-business-sale-legacy-stakeholders.md`.
- **Полнота:** полный пользовательский оригинал сохранён: исходная ситуация, полный диалог, саморазбор, факты/гипотезы/неизвестное, оценка навыков, главный вывод и предложение MI-31–33.
- **Индексы:** Casebook, Learning Log, Archive Index и статус Module III обновлены; все указывают на один канонический оригинал.
- **Проверка:** после синхронизации выполнено контрольное чтение канонического файла и связанных записей. Полный файл MI-30 в Library прочитан до заключительного абзаца; в GitHub проверены все разделы и заключение. В Module III найден ровно один самостоятельный файл MI-30; краткая реконструкция в GitHub заменена на месте, второй реконструированный файл не сохранялся.
- **Компетенции и контроль изменений:** уровни не повышены, Competency Register не изменён; `main`, PR, merge и deployment не затрагивались.

## Module III / MI-31 — full-original reconciliation (2026-11-10)

- GitHub canonical path `docs/psychology/dialogues/MI-31-ownership-responsibility-family-loyalty-manager-independence.md` now contains the complete user-supplied original, replacing the concise reconstructed case summary in place.
- Library canonical file: `/Dasha/Module III/MI-31-heir-independent-manager-conflict-of-interest.md`. Exactly one standalone MI-31 file remains in the Module III folder.
- Learning Log and Casebook updated in GitHub and Library; Archive Index updated in Library; Module III status table updated in GitHub.
- A superseded duplicate Casebook Library copy was deleted. Older dated Learning Log snapshots remain historical snapshots, not competing canonical current files.
- The source contains no numeric user rating; the prior erroneous 10/10 entry was removed. Competency Register and competency levels were not changed.
- Verification: full dialogue, self-review, facts/hypotheses/unknowns, skills assessment and MI-32 next-step section are present in the standalone source.


## 2026-11-10 — MI-32 — синхронизация архива закрыта

- **Канонический файл GitHub:** `docs/psychology/dialogues/MI-32-professional-independence-under-family-and-investment-council-pressure.md` на рабочей ветке `docs/restore-module-iii-archive-2026-11-06-current`.
- **Канонический файл Library:** `/Dasha/Module III/MI-32-professional-independence-under-family-and-investment-council-pressure.md`.
- **Полнота:** оригинал содержит исходную ситуацию, полный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценку навыков и направление MI-33.
- **Индексы:** Casebook, Learning Log и Archive Index содержат запись MI-32; Module III archive status обновлён в GitHub.
- **Проверка:** в `/Dasha/Module III` найден ровно один самостоятельный файл MI-32; размер канонического файла — 25 559 байт. Полный текст сопоставлен с GitHub-источником (14 263 символа).
- **Компетенции и контроль изменений:** числовая пользовательская оценка в исходнике отсутствует; повышения уровней и изменения Competency Register нет. `main`, PR, merge и deployment не затрагивались.

## 2026-11-10 — MI-33 — синхронизация архива

- **Канонический файл GitHub:** `docs/psychology/dialogues/MI-33-integrated-multi-stakeholder-family-capital-conflict.md` на ветке `docs/restore-module-iii-archive-2026-11-06-current`.
- **Канонический файл Library:** `/Dasha/Module III/MI-33-integrated-multi-stakeholder-family-capital-conflict.md`.
- **Полнота:** оригинал содержит 7 разделов и полный текст пользовательской симуляции; краткая реконструкция в GitHub заменена полным исходником.
- **Индексы:** Archive Index, Casebook и Learning Log дополнены записью MI-33; Module III Archive Status и Psychology README обновлены в GitHub.
- **Дубликаты:** до загрузки отдельного файла MI-33 в Library не было; после загрузки должен оставаться ровно один канонический standalone-файл.
- **Оценка и компетенции:** числовая пользовательская оценка в оригинале отсутствует; Competency Register и уровни не менялись.
- **Контроль изменений:** `main`, PR, merge и deployment не затрагивались.


## 2026-11-10 — Cross-module archive audit and superseded-copy deletion

- GitHub current working branch: `docs/restore-module-iii-archive-2026-11-06-current`.
- The earlier MI-19, MI-20, MI-21, and MI-22 short/reconstructed standalone lesson files were deleted after their full user-supplied originals had been verified. The MI-32 short duplicate had already been deleted. The complete originals remain the only standalone lesson files for those sessions.
- The MI-12 status was corrected: the complete user-supplied original was received on 2026-11-08; the old short reconstruction was deleted. MI-12 is classified as a complete original lesson.
- The full Module II-A archive is 13/13 in GitHub and Library. Lesson 13 was aligned to its full Library original and verified exact. Lesson 9 now has a formatted target-folder copy that matches the GitHub PR #7 branch exactly; neither old Project-linked Lesson 9 nor Lesson 11 attachment remains in the current Library inventory.
- Remaining Library import gaps: Module II Lessons 1–6; investment-environment Lessons 8–12 and Integration Practice 1. Module I's 518-line source is identified in the Learning Log but is not yet a standalone GitHub/Library file.
- No competency levels changed. The current canonical lesson rule is one complete standalone original per lesson; short Casebook entries remain navigation only.


## 2026-11-11 — Module II / Module II-A Library import and relocation

- **Module II:** six complete originals were fetched from `docs/psychology/lessons/` on GitHub `main` and imported into `/Dasha/Module II/`. The Library files contain the complete lesson text, including the full simulations, analysis, and self-review sections where present. No summaries or shortened descriptions were imported.
- **Module II-A:** the 13 complete originals were already in Library under `/Dasha/psychology/lessons/`. Eleven records were moved into `/Dasha/Module II-A/` using their existing Library identities.
- **Blocked relocation:** the Library mutation service rejected moves for `SITUATIONAL-THINKING-LESSON-09-CONVENIENT-VERSION-OF-EVENTS.md` and `SITUATIONAL-THINKING-LESSON-11-MULTIPLE-SIDES-OF-PRESSURE.md` with `project_library_mutation_unsupported`. Both original records remain at `/Dasha/psychology/lessons/`; no copies were created.
- **Verification:** `/Dasha/Module II/` lists six standalone files; `/Dasha/Module II-A/` lists eleven; the two remaining full originals are still discoverable in the recursive `/Dasha` Library listing at the legacy path.
- **Competencies:** no competency level or professional status was changed by this archival operation.


## 2026-11-11 — Module II-A Lesson 9 formatting and pointer reconciliation

- Uploaded the complete formatted Lesson 9 to `/Dasha/Module II-A/SITUATIONAL-THINKING-LESSON-09-CONVENIENT-VERSION-OF-EVENTS.md`. The full lesson was preserved; only Markdown structure and formatting were normalized, with the scraper fragment `Annual Reviews+2` removed.
- Updated GitHub file `docs/psychology/lessons/SITUATIONAL-THINKING-LESSON-09-CONVENIENT-VERSION-OF-EVENTS.md` on PR #7 head branch `docs/restore-module-iii-archive-2026-11-06-current`. Readback verified exact parity with the Library target file (10,576 characters). The Psychology README on that branch already contains the Lesson 9 link. PR #7 remains open; `main` has not been changed or merged.
- Updated private Dasha Assistant plugin to v0.3.9. Added `knowledge/MODULE-II-A-ARCHIVE-POINTER.md` with the exact Library path and GitHub PR-branch URL, plus the rule not to treat the PR revision as merged to `main`.
- **Historical status at the time of this entry:** the original Lesson 9 and Lesson 11 records were still Project-linked in the legacy location. The user later removed both old attachments after the canonical full copies had been created in `/Dasha/Module II-A/`. Current recursive Library inventory no longer shows either legacy record.
- **Historical verification at that time:** `/Dasha/Module II-A/` had 12 target files and two legacy Project-linked originals. Both legacy attachments were subsequently replaced by canonical target-folder copies and removed by the user. No competency levels changed.

## 2026-11-11 — Module II-A Lesson 11 formatting and synchronization

- Uploaded the complete formatted Lesson 11 to `/Dasha/Module II-A/SITUATIONAL-THINKING-LESSON-11-MULTIPLE-SIDES-OF-PRESSURE.md`; the original full text was preserved. Only Markdown structure was normalized and the extraction-only `souryokomon.com` fragment was removed.
- Updated GitHub file `docs/psychology/lessons/SITUATIONAL-THINKING-LESSON-11-MULTIPLE-SIDES-OF-PRESSURE.md` on PR #7 head branch `docs/restore-module-iii-archive-2026-11-06-current`. Readback verified exact parity with the Library target file (11,287 characters). PR #7 remains open; `main` has not been changed or merged.
- Historical status at the time of this entry: the old Lesson 9 attachment had been removed; the old Lesson 11 attachment was removed by the user subsequently. Neither legacy attachment appears in the current Library inventory.
- `/Dasha/Module II-A/` now contains 13 canonical full lesson files. No competency levels or professional status changed.


## 2026-11-11 — reconciliation of outstanding archive discrepancies

- **Module I duplicate:** two Library files in `/Dasha/Module I/` were read and compared; both are exact copies of the 518-line GitHub original (35,021 extracted characters). A move of the `(1)` duplicate to `/Dasha/archive/duplicate-source-copies/` was attempted using its exact Library identity and rejected with `project_library_mutation_unsupported`. Both copies are preserved; no deletion was attempted.
- **Module II:** all 6 Library originals match their GitHub `main` counterparts exactly.
- **Module II-A:** all 13 Library originals are present; Lessons 9 and 11 match PR #7 branch files exactly. The user removed both previous Project-linked legacy attachments. PR #7 remains open and unmerged; this is not a `main` synchronization.
- **Module III:** all 33 canonical originals are present. MI-33 was read through its Library artifact ID and matched GitHub exactly (421 lines; 22,512 extracted characters). The direct folder-list endpoint returned 32 items in one request, but search and full readback confirm MI-33 exists; treat this as a listing inconsistency. MI-31 matches exactly. MI-05 has 100 matching nonblank lines; the only differences are Markdown table boundary pipes in two tables. No substantive lesson text discrepancy remains.
- **Investment-environment psychology:** standalone GitHub files exist for Lessons 8–12 and Integration Practice 1, but Library mirrors are absent. Lesson 11 provenance is unconfirmed; Lesson 12 is a reconstructed archival edition, not a verbatim transcript. The introductory item and Lessons 2–7 have no standalone full-source files. Lesson 4's complete original was supplied in chat on 2026-11-04 but is not present as a standalone archive file; do not reconstruct it.
- **Casebook:** Library and GitHub copies are not text-identical. The Library copy contains unique historical material. This is a preservation/merge issue, not a reason to overwrite either copy. A controlled merge remains open.
- **Competencies:** no competency level or professional status changed during reconciliation.

## 2026-11-12 — Psychology domain separation and provenance addendum

- The complete 87-entry Psychology chronology is canonical in `docs/psychology/LEARNING-HISTORY.md` v5.2. The global Learning Log v1.0 is now an index for explicitly accepted cross-domain transfers only.
- The Psychology competency matrix, evidence, active queue, and complete v1.1–v3.2 history are canonical in `docs/psychology/COMPETENCY-REGISTER.md` v3.2. The global Competency Index v1.0 contains Dasha Core/general competencies and pointers to independent professional domains.
- Library `Dasha-Learning-Log.md` v5.0 and `Dasha-Competency-Register.md` v3.1 remain legacy copies. They are not mirrors of the new Psychology domain files. A supported upload and readback is still required.
- Investment Lesson 11 is not source-verified; Lesson 12 is explicitly reconstructed. Neither may be labelled a verbatim user-supplied original until the exact source is found and compared.
- The full Lesson 4 original was supplied in the 2026-11-04 conversation, but no standalone source file is present in the current archive. Lessons 2–7 and the introductory stage also lack standalone full-source files.
- Module III recursive Library inventory currently returns 33 files and confirms MI-33. The older 32-item direct-list result is a historical listing inconsistency.
- A deletion attempt for the exact duplicate Module I `(1)` file returned `project_library_mutation_unsupported`; the canonical file and duplicate remain. No further mutation attempt was made.
