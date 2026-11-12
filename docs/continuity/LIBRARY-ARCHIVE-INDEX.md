# Dasha — Library and Learning Archive Index

**Updated:** 2026-11-12 (Psychology domain separation and provenance reconciliation)  
**Purpose:** Navigation map for the current Library records and the verified learning archive in the Dasha GitHub repository.

## Current verified archive map — 2026-11-12

The following is the current map. Earlier sections below are retained as dated history and must not override this section.

| Block | GitHub location | Library location | Verified state |
|---|---|---|---|
| Module I | `docs/psychology/lessons/MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE.txt` on PR #7 branch | `/Dasha/Module I/` | Complete 518-line original. Two Library files are exact duplicates; one deletion attempt was rejected as a Project attachment. |
| Module II | Six original lesson files on `main` | `/Dasha/Module II/` | 6/6 complete originals present. |
| Module II-A | `docs/psychology/lessons/SITUATIONAL-THINKING-LESSON-01…13` on PR #7 branch | `/Dasha/Module II-A/` | 13/13 present. Twelve exact after newline normalization; Lesson 10 differs only in blank-line formatting. |
| Module III | `docs/psychology/dialogues/MI-01…MI-33` on PR #7 branch | `/Dasha/Module III/` | 33/33 full originals present. |
| Psychology Learning History | `docs/psychology/LEARNING-HISTORY.md`, PR #7 branch, v5.2 | No domain-specific mirror; legacy `/Dasha/Dasha-Learning-Log.md` v5.0 | 87 Psychology entries moved into the canonical domain history; Library legacy copy is not synchronized. |
| Psychology Competency Register | `docs/psychology/COMPETENCY-REGISTER.md`, PR #7 branch, v3.2 | No domain-specific mirror; legacy `/Dasha/Dasha-Competency-Register.md` v3.1 | Domain-specific register created; Library legacy copy is not synchronized. No competency level changed. |
| Learning System | `docs/learning/LEARNING-SYSTEM.md`, PR #7 branch | `/Dasha/LEARNING-SYSTEM.md` | GitHub now defines domain-specific histories and registers; the Library copy predates this separation and is not synchronized. |
| Personality charter | `docs/dasha-personality-development-and-competencies.md`, PR #7 branch v3; `main` remains v2 | `/Dasha/archive/dasha-personality-development-and-competencies-v1-legacy.md` (archived legacy v1) | PR branch v3 adds the approved separate risk-management track; until merge, `main` v2 remains canonical. Plugin core skill is v2 and matches `main`, not the proposed v3. Library v1 is preserved as a legacy snapshot pending controlled migration of unique general-development rules. |
| Casebook | `docs/psychology/CASEBOOK-AND-DIALOGUE-ARCHIVE.md`, PR #7 branch | Library copy moved to trash 2026-11-12 | Unique verbatim fragments and the archive-preservation decision were transferred into the Psychology Learning History; GitHub Casebook is a link-only index. |
| Sync Gap Register | `docs/continuity/LIBRARY-SYNC-GAP-REGISTER.md`, PR #7 branch | Library copy moved to trash 2026-11-12 | Current GitHub copy is authoritative; historical differences are preserved in its dated sections. |
| Archive Index | `docs/continuity/LIBRARY-ARCHIVE-INDEX.md`, PR #7 branch | Library copy moved to trash 2026-11-12 | Current GitHub copy is authoritative; dated historical records remain in the index. |

**Repository state:** `main` is `dd012eb` at the 2026-11-12 check. PR #7 branch `docs/update-root-readme-landing-page` is 499 commits ahead / 17 behind, merge base `c56dfd7`; it remains open and unmerged. Do not treat PR-branch files as merged into main.

**Library inventory:** 78 files under `/Dasha/`; Module I 2, Module II 6, Module II-A 13, Module III 33, archive 16. The separate Cyrillic `/Даша/` folder is absent. A byte-identical root-level copy of `/Dasha/Photo/PHOTO_DASHA_3.png` was moved to trash on 2026-11-12; the project-folder copy remains.

**Cleanup rule:** preserve all complete original lessons and unique historical records. Move obsolete summaries and service copies to trash only after verifying that their unique material is preserved in the canonical GitHub records. The remaining Module I duplicate could not be removed because the Library API classifies it as a Project attachment.

## Current cross-module coverage — 2026-11-11

| Learning block | GitHub archive | Library standalone mirror | Current note |
|---|---|---|---|
| Module I — active listening | Complete 518-line user-supplied original in GitHub | `/Dasha/Module I/MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE.txt` plus an exact duplicate `(1)` record | Both Library copies contain the same 35,021 extracted characters and match the GitHub source. The `(1)` copy is retained because the Library mutation API rejected moving it; do not delete it without a supported operation |
| Module II — psychodynamics | Six complete original lesson files on GitHub main | Six complete originals mirrored at `/Dasha/Module II/` | Imported from GitHub main; full lesson bodies preserved; no competency promotion |
| Module II-A — situational thinking | Lessons 1–13 complete originals on the active GitHub PR branch; not yet merged to `main` | 13 full originals at `/Dasha/Module II-A/` | 13/13 full originals are present. Lessons 9 and 11 match the GitHub PR #7 branch exactly. The user removed the old Project-linked records for both lessons; neither legacy attachment is present in the current Library inventory. PR #7 remains unmerged |
| Module III — Motivational Interviewing | MI-01…MI-33 complete originals | MI-01…MI-33 present | 33/33 canonical files verified. MI-33 is readable and exactly matches GitHub (421 lines; 22,512 extracted characters), although one direct folder listing intermittently returns only 32 entries. MI-05 differs only in Markdown table delimiters; substantive nonblank text matches. MI-31 matches exactly |
| Investment-environment psychology | Standalone files for Lessons 8–12 and Integration Practice 1 | Not yet mirrored | Lessons 8–10 contain supplied teaching material with simulated/reconstructed dialogue; Lesson 11 provenance unconfirmed; Lesson 12 reconstructed edition. Opening item and Lessons 2–7 lack standalone full-source files. |

## Source-of-truth hierarchy

1. `docs/dasha-personality-development-and-competencies.md` — canonical Dasha charter; `main` v2, PR #7 proposes v3 with Psychology and Risk Management as separate active directions.
2. `docs/psychology/DOMAIN-ARCHITECTURE.md` — Psychology domain boundary and archive contract.
3. `docs/psychology/LEARNING-HISTORY.md` — sole canonical Psychology chronology, v5.2.
4. `docs/psychology/COMPETENCY-REGISTER.md` — sole canonical Psychology evidence and queue, v3.2.
5. `docs/learning/LEARNING-LOG.md` and `COMPETENCY-REGISTER.md` — cross-domain transfer log and competency index only, v1.0.
6. `docs/learning/LEARNING-SYSTEM.md` — rules connecting domains, chats, Library, and plugin.
7. Psychology Casebook and standalone source files — case records and original lesson materials.
8. Plugin core skill — portable runtime copy of the canonical charter; it is not a second learning archive.

GitHub repository: https://github.com/olegsh247-stack/Dasha/tree/docs/update-root-readme-landing-page

## Current Library records

- `Dasha-Learning-Log.md` — Library v5.0 is a legacy pre-domain-split copy. GitHub Psychology Learning History v5.2 is canonical; no domain-specific Library mirror exists. The Library file still needs a supported update and readback. The v3.3 pre-merge snapshot and GitHub delta are preserved in `/Dasha/archive/`.
- `Dasha-Competency-Register.md` — Library v3.1 is a legacy pre-domain-split copy. GitHub Psychology Competency Register v3.2 is canonical; no domain-specific Library mirror exists. No competency levels changed during the domain separation.
- `dasha-personality-development-and-competencies.md` — charter v2 remains canonical on `main`; PR #7 proposes v3. The legacy Library v1 file has been moved to `/Dasha/archive/dasha-personality-development-and-competencies-v1-legacy.md`. The plugin's `skills/dasha-core/SKILL.md` is currently v2 and matches `main`; synchronization to proposed v3 is pending. No exact duplicate charter file appears in the current `/Dasha` Library inventory.
- `LEARNING-SYSTEM.md` — GitHub rules now define domain-specific histories/registers; the Library copy is a legacy version awaiting controlled update.
- `Dasha-Casebook-and-Dialogue-Archive.md` — obsolete Library case-summary archive moved to trash on 2026-11-12 after its unique verbatim fragments and archive-preservation decision were transferred into the GitHub Learning Log. The current GitHub Casebook is a link-only index.
- `Module III/MI-19-when-change-seems-impossible.md` — sole canonical complete user-supplied MI-19 consultation and self-review; no numeric rating or competency-level promotion.
- `Module III/MI-20-cumulative-strain-and-portfolio-leadership.md` — sole canonical complete user-supplied MI-20 lesson, full consultation simulation, and professional self-review; the earlier short standalone reconstruction was replaced in place by the full original; 10/10 qualitative feedback; no competency-level promotion.
- `Module III/MI-21-high-performance-and-team-silence.md` — sole canonical complete user-supplied MI-21 lesson, full consultation simulation, and professional self-review; the earlier short standalone reconstruction was replaced in place by the full original; 10/10 qualitative feedback; no competency-level promotion.
- `Module III/MI-22-psychological-language-as-pressure.md` — sole canonical complete user-supplied MI-22 lesson, including the full consultation simulation, self-review, autonomy/pseudo-autonomy model, and competency assessment; 10/10 qualitative feedback; no competency-level promotion. The full original is the sole canonical lesson file.
- `Module III/MI-23-price-of-change-when-system-resists.md` — sole canonical complete user-supplied MI-23 lesson, including full consultation, self-review, psychological/organizational/investment differential model, role boundaries, and MI-24 next-practice brief; 10/10 qualitative feedback; no competency-level promotion. The duplicate concise reconstruction file has been deleted; only the complete user-supplied original remains as a standalone lesson source.
- `Module III/MI-24-leader-as-team-decision-bottleneck.md` — sole canonical complete user-supplied MI-24 original, including full consultation, professional self-review, skill assessment, and conclusion; the prior concise reconstruction was replaced in place; 10/10 qualitative feedback; no competency-level promotion.
- `Module II/` — six complete original psychodynamics lessons imported from GitHub `main`; no summaries or shortened substitutes.
- `Module II-A/` — all 13 complete situational-thinking originals are in the target folder. Lessons 9 and 11 match the GitHub PR #7 branch. The user removed both old Project-linked attachments; neither legacy record is present in the current Library inventory.
- `Dasha-Sync-Gap-Register.md` — stale Library service copy moved to trash on 2026-11-12; the current register is maintained in GitHub at `docs/continuity/LIBRARY-SYNC-GAP-REGISTER.md`.
- `LESSON-11-PSYCHOLOGICAL-PRESSURE-COERCION-FINANCIAL-FRAUD.md` and the user-supplied source files — lesson/source material. `MODULE-I-ORIGINAL-USER-SUPPLIED-SOURCE.txt` at `/Dasha/Module I/` is the canonical Module I Library path; an exact `(1)` duplicate remains because the Library mutation API rejected its move; its GitHub archival copy is linked in the Psychology README. Other generic `Вставленный текст*.txt` files must still be individually mapped before any action; do not delete based on filename alone.

## Psychology archive in GitHub

- [Psychology knowledge-base index](https://github.com/olegsh247-stack/Dasha/blob/docs/update-root-readme-landing-page/docs/psychology/README.md)
- [Casebook and dialogue archive](https://github.com/olegsh247-stack/Dasha/blob/docs/update-root-readme-landing-page/docs/psychology/CASEBOOK-AND-DIALOGUE-ARCHIVE.md)
- [Professional model](https://github.com/olegsh247-stack/Dasha/blob/docs/restore-module-iii-archive-2026-11-06-current/docs/psychology/PROFESSIONAL-MODEL.md)
- [Learning system](https://github.com/olegsh247-stack/Dasha/blob/docs/restore-module-iii-archive-2026-11-06-current/docs/learning/LEARNING-SYSTEM.md)
- [Learning capture template](https://github.com/olegsh247-stack/Dasha/blob/docs/restore-module-iii-archive-2026-11-06-current/docs/learning/LEARNING-CAPTURE-TEMPLATE.md)
- [Current state](https://github.com/olegsh247-stack/Dasha/blob/docs/restore-module-iii-archive-2026-11-06-current/docs/continuity/CURRENT-STATE.md)
- [Corrections and standards](https://github.com/olegsh247-stack/Dasha/blob/docs/restore-module-iii-archive-2026-11-06-current/docs/continuity/CORRECTIONS-AND-STANDARDS.md)

## Archive coverage and evidence boundaries

- Situational-thinking Lessons 1–13: complete user-supplied originals are archived as standalone GitHub files and in Library. All 13 files are in `/Dasha/Module II-A/`. Lessons 9 and 11 in the target folder match the GitHub PR #7 branch files exactly. The user removed both old Project-linked attachments; neither legacy record is present in the current Library inventory. PR #7 is not merged to `main`.
- The former four-dialogue situational-thinking reconstruction file was deleted on 2026-11-12. No reconstructed standalone dialogue archive is retained; historical mentions in the Learning Log are provenance only.
- ST-10–ST-14: case summaries in the casebook; do not describe them as full original transcripts unless the source is separately verified.
- MI-1…MI-33: completed training sequence; simulations and qualitative user feedback are not independent MI fidelity assessment or clinical qualification.
- Module II: six supplied complete lesson originals are archived in sequence in GitHub and mirrored in `/Dasha/Module II/`.
- Investment psychology Lessons 8–12 and Integration Practice 1: standalone GitHub files exist, but Lesson 11 provenance is unconfirmed and Lesson 12 is reconstructed; no Library mirrors.
- The full Casebook index is present in Library. Module III originals MI-01–MI-33 are present as standalone files in `/Dasha/Module III/`; MI-33 was read and matched against GitHub even though one direct folder listing omitted it. The Casebook is an index and provenance record; it is not a substitute for every standalone source file.

## Synchronization status — 2026-11-05

- The Library Learning Log is **v3.9**, one consolidated master, including MI-06, MI-07, MI-08, and MI-09 entries. It preserves all 16 detailed GitHub entries and the five Library-only reconciliation records. The pre-merge v3.3 snapshot and delta are in `/Dasha/archive/`.
- The Library Competency Register is **v2.7**, one consolidated master. It includes the missing v2.5, v2.4, and later v2.3 history records. The competency matrix, active queue, and all competency levels remain unchanged. The pre-merge v2.6 snapshot and history delta are in `/Dasha/archive/`.
- `LEARNING-SYSTEM.md` has been updated from the current GitHub version; its content matches apart from the final newline.
- The canonical charter remains in the Library root and is byte-for-byte identical to the duplicate moved into `/Dasha/archive`; the plugin core skill was previously verified as an exact mirror of the GitHub charter.
- The Casebook index is mirrored in Library. Module III originals MI-01–MI-09 are copied to `/Dasha/Module III/`; the broader standalone source archive is not yet mirrored as a complete set.
- Historical files and audit records were preserved. **Current rule (2026-11-10 onward):** after verifying the complete canonical original, delete the superseded short/reconstructed standalone lesson file; do not retain it as a second lesson artifact. Historical log entries may record that a reconstruction once existed, but they are not standalone lesson copies.

GitHub remains the canonical repository for the full source archive. The central Learning Log and Competency Register are consolidated in single master files, and the Casebook index is mirrored. The remaining limitation is that standalone source lessons and dialogue files are not yet copied as a complete set; GitHub remains the canonical full source archive.


## Update — 2026-11-07: Module III / MI-06

- The full user-supplied MI-06 original, “When a person agrees to change but returns to previous behaviour,” is now preserved in `/Dasha/Module III/MI-06-RETURN-TO-PREVIOUS-BEHAVIOUR.md`.
- The pre-existing MI-06 Casebook summary has been linked to the full original; no duplicate case was created.
- The Library Casebook and Learning Log have been updated. The Learning Log records the scientific-source qualification and explicitly notes that no numeric user rating was supplied with this lesson.
- Scientific correction: the 2025 workplace cluster-randomized trial (28 workplaces, 225 staff) did not find a substantive average effect on self-reported progress at four weeks and reported an unexpected increase in anxiety. Its findings support caution about interventions that focus on individual motivation while external barriers remain.
- The MI-06 file is a user-supplied teaching lesson, not a verbatim transcript of a real consultation. No competency level was changed.


## Update — 2026-11-07: Module III / MI-07

- The complete user-supplied MI-07 original, “Когда человек хочет не изменений, а чтобы от него отстали,” is preserved in `/Dasha/Module III/MI-07-WHEN-PERSON-WANTS-TO-BE-LEFT-ALONE.md`.
- The pre-existing MI-07 Casebook summary for Marina has been linked to the full original; no duplicate case was created.
- The Library Casebook and Learning Log are updated. The Learning Log records the standing 10/10 qualitative feedback convention and the evidence boundary.
- The cited 2026 workplace SDT meta-analysis was identified as Hagger & McAnally Star (2026), DOI 10.1002/smi.70151. It includes 192 studies and 93,552 participants, but the included studies are correlational; causal inference is not supported.
- No Competency Register level was changed. The lesson is a fictional teaching simulation, not real-client practice or independent MI validation.


## Update — 2026-11-07: Module III / MI-08

- The complete user-supplied MI-08 original, “Мне всё равно: безразличие, истощение или защита?”, is preserved in `/Dasha/Module III/MI-08-INDIFFERENCE-EXHAUSTION-OR-DEFENCE.md`.
- The pre-existing MI-08 Casebook summary for Ilya has been linked to the full original; no duplicate case was created.
- The Library Casebook and Learning Log have been updated; the Learning Log is now v3.9 and records the standing 10/10 qualitative-feedback convention.
- WHO's ICD-11 framing of burnout as an occupational phenomenon, not a medical condition, was checked. The Wendsche & Lohmann-Haislah meta-analysis (86 publications, 91 independent samples, 38,124 employees) supports the distinction between recovery-oriented detachment outside work and persistent disengagement at work.
- The archive note adds a professional safeguard for HR referrals: clarify who the client is, the referral purpose, confidentiality limits, and any reporting to HR before the session. The fictional employee's account of the promotion decision remains unverified.
- No Competency Register level was changed. The lesson is a fictional teaching simulation, not real-client practice or independent MI validation.


## Update — 2026-11-08: Module III / MI-09

- The complete user-supplied MI-09 original, “Когда сотрудник внешне соглашается, но внутренне сопротивляется,” is preserved in `/Dasha/Module III/MI-09-FORMAL-AGREEMENT-INTERNAL-RESISTANCE.md`.
- The pre-existing MI-09 Casebook summary for Pavel has been linked to the full original; no duplicate case was created.
- The Library Casebook and Learning Log have been updated; the Learning Log is now v4.0 and records the 10/10 qualitative-feedback convention.
- Morrison (2023), *Employee Voice and Silence: Taking Stock a Decade Later*, and Oreg & Sverdlik (2026), *Responses to Organizational Change: Evolution of the Concept, Established Findings, and Future Directions*, were identified and checked.
- The appended research note distinguishes employee silence from inferred motive and describes organizational-change responses as multidimensional and context-dependent. Technical system failures and management conduct in the fictional case remain unverified.
- No Competency Register level was changed. The lesson is a fictional teaching simulation, not real-client practice or independent MI validation.


## Update — 2026-11-08: Module III / MI-10

- The full user-supplied original lesson “Занятие №10. Когда сотрудник не хочет меняться” is the sole canonical MI-10 record: `/Dasha/Module III/MI-10-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The research note verifies Slemp et al. (2018), Hagger & McAnally Star (2026), Magill et al. (2018), Miller (2023), and Oreg & Sverdlik (2026), while preserving causal and transfer limitations.
- The original explicitly states that no numeric rating had been given; no rating is recorded.
- The Casebook and Learning Log point to this single source. No Competency Register level was changed.

## Update — 2026-11-08: Module III / MI-11

- The complete user-supplied original lesson “Я хочу карьерного роста, но не хочу становиться руководителем” is the sole canonical MI-11 record: `/Dasha/Module III/MI-11-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The previous shorter reconstructed GitHub dialogue is superseded and removed; the Casebook now points to the single full original.
- The research note checks Magill et al. (2018) on MI process evidence and Slemp et al. (2018) on workplace autonomy support, while explicitly limiting transfer from clinical MI studies and causal interpretations.
- The original source says the rating was pending at the time it was written. The separate existing archive record of a 10/10 user evaluation dated 2026-11-03 is retained as qualitative feedback, not as part of the source.
- No Competency Register level was changed.

## Update — 2026-11-08: Module III / MI-12

- The complete user-supplied original lesson “Я хочу высказываться, но после прошлой ошибки предпочитаю молчать” is the sole canonical MI-12 record: `/Dasha/Module III/MI-12-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The previous shorter reconstructed GitHub dialogue is superseded and removed; the Casebook now points to the full original.
- The separate research note verifies Edmondson (1999), DOI 10.2307/2666999, as a 51-team field study of team psychological safety and learning behaviour, while explicitly limiting individual and causal conclusions.
- The supplied original has no numeric rating. The separate pre-existing 10/10 user-feedback record dated 2026-11-03 is retained as qualitative feedback, not as part of the source.
- No Competency Register level was changed.

## Update — 2026-11-08: Module III / MI-13

- The complete user-supplied original lesson “Я хочу уйти, но чувствую, что подвожу команду” is the sole canonical MI-13 record: `/Dasha/Module III/MI-13-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- The previous shorter reconstructed GitHub dialogue is superseded and removed; the Casebook points to the complete original.
- The separate research note checks Bowling et al. (2015) on workload and turnover intention and Michel et al. (2011) on role stressors and work–family conflict, while distinguishing population-level associations from individual causation.
- The supplied original contains no numeric rating; the standing 10/10 user-feedback convention is recorded separately as qualitative feedback, not inserted into the original.
- No Competency Register level was changed.



## Update — 2026-11-08: Module III / MI-14

- The complete user-supplied MI-14 original is archived at `/Dasha/Module III/MI-14-salary-review-and-gratitude.md` and is the sole canonical source.
- The earlier reconstructed English dialogue in GitHub was replaced by the full Russian original; the Casebook now points to that source.
- Separate research notes distinguish gratitude from felt obligation and describe workplace self-determination evidence without claiming that it establishes salary entitlement or predicts negotiation outcomes.
- The separate pre-existing 10/10 user evaluation is retained as qualitative feedback, not inserted into the original.
- No Competency Register level was changed.


## Update — 2026-11-08: Module III / MI-15

- The complete user-supplied MI-15 original, “Мне предлагают повышение, но я не уверен, что справлюсь”, is preserved in `/Dasha/Module III/MI-15-promotion-and-readiness.md`; it replaces the earlier reconstructed version as the sole canonical Library source.
- The Casebook contains one MI-15 entry and links to the full original. The Learning Log is v4.7 and contains the MI-15 learning record.
- The separate research note covers leader-role transition, role ambiguity and role clarity, and the MI process. It does not determine Сергей's individual readiness or recommend accepting/rejecting the offer.
- The separate 10/10 user evaluation is retained as qualitative feedback, not inserted into the original or treated as independent supervision or competency assessment.
- No Competency Register change. No main-branch merge or PR.


## Update — 2026-11-08: Module III / MI-16

- The complete user-supplied MI-16 original is archived at `/Dasha/Module III/MI-16-client-abuse-and-boundaries.md`; it replaces the previous concise reconstructed case record as the sole canonical source.
- The Casebook contains one MI-16 entry. The Learning Log is v4.8 and contains one MI-16 learning record.
- The separate research note covers customer mistreatment and supervisory context, while distinguishing population-level findings from conclusions about Анна.
- The user explicitly rated the lesson maximum / 10/10; this is qualitative feedback, not independent supervision or competency assessment.
- No Competency Register change.



## Update — 2026-11-08: Module III / MI-17

- The complete user-supplied MI-17 original, “Контроль, ответственность и страх отпустить”, is archived at `/Dasha/Module III/MI-17-control-responsibility-fear-of-letting-go.md`; it replaces the previous concise reconstructed record as the sole canonical source.
- The original dialogue, four competing hypotheses, MI skill review, self-review, and two-week experiment are preserved. A separate research note distinguishes autonomy support and context-dependent delegation from any claim that constant control is always harmful.
- The Casebook contains one MI-17 entry. The Learning Log is v4.9 and contains one MI-17 record.
- The user explicitly rated MI-17 10/10; this is qualitative feedback, not independent supervision or competency assessment.
- No Competency Register change. No main-branch merge or PR.


## Verification update — 2026-11-08: MI-17 Library ↔ GitHub

- The canonical full MI-17 source and Casebook were fetched back from GitHub branch `docs/restore-module-iii-archive-2026-11-06-current` and compared with the Library copies; both matched exactly (14,538 and 46,128 characters respectively at verification).
- GitHub Learning Log is version 5.0 and contains the MI-17 full-source record and the follow-up learning correction. Module III Archive Status and Psychology README point to the full canonical lesson.
- No merge to `main` and no pull request were created.


## Update — 2026-11-08: Module III / MI-18

- The complete user-supplied original MI-18 lesson, “Когда клиент хочет измениться, но не хочет терять власть”, is archived at `/Dasha/Module III/MI-18-control-status-indispensability.md` and is the sole canonical source.
- The earlier concise reconstructed MI-18 record has been deleted; only the complete original remains.
- The original includes the full consultation, five competing hypotheses, self-review, limitations, E2–E3 qualitative self-assessment, and the user's 10/10 feedback and format-standard decision.
- The 10/10 is qualitative feedback, not independent supervision or competency assessment. No Competency Register level was changed.
- GitHub copy: `docs/psychology/dialogues/MI-18-control-status-indispensability.md` on branch `docs/restore-module-iii-archive-2026-11-06-current`. No PR or merge to `main`.


## Update — 2026-11-08: Module III / MI-20

- The complete user-supplied original MI-20 lesson, “Согласен со всем, но ничего не меняется”, is archived at `/Dasha/Module III/MI-20-cumulative-strain-and-portfolio-leadership.md` and is the sole canonical source.
- The former concise reconstructed MI-20 file was deleted on 2026-11-12; only the full original remains as a standalone lesson source. The Learning Log retains the historical fact of replacement.
- The full consultation simulation and professional self-review are preserved. User feedback: 10/10, qualitative only; no Competency Register level changed.
- GitHub canonical copy and Library copy were synchronized on branch `docs/restore-module-iii-archive-2026-11-06-current`. No PR or merge to `main`.

- `Module III/MI-22-psychological-language-as-pressure.md` — sole canonical complete user-supplied MI-22 lesson, including consultation simulation, self-review, and autonomy/pseudo-autonomy framework; 10/10 qualitative feedback; no competency-level promotion. The earlier concise Casebook/Learning Log record is now only an index summary, not a second lesson.

## Update — 2026-11-09: Module III / MI-25

- The complete user-supplied original “MI-25. Автономия, за которую наказывают” is preserved at `/Dasha/Module III/MI-25-autonomy-dissent-hidden-managerial-consequences.md` and in GitHub `docs/psychology/dialogues/MI-25-autonomy-dissent-hidden-managerial-consequences.md` on branch `docs/restore-module-iii-archive-2026-11-06-current`.
- The previous concise reconstructed MI-25 standalone file has been deleted; there is one canonical full lesson source.
- The Casebook, Learning Log, Module III Archive Status, and Psychology README now point to the full original.
- The existing 10/10 entry remains qualitative feedback only. No Competency Register level was changed. No main-branch merge or PR.

## Update — 2026-11-09: Module III / MI-26 — canonical source restored

- The sole canonical standalone lesson is `/Dasha/Module III/MI-26-family-succession-loyalty-and-boundaries.md`, matching GitHub `docs/psychology/dialogues/MI-26-family-succession-loyalty-and-boundaries.md` on branch `docs/restore-module-iii-archive-2026-11-06-current`.
- The earlier reconstructed Library copy was deleted and replaced in place with the complete user-supplied Russian original. The four parts are preserved: consultation dialogue, professional self-review, skill assessment, and conclusion/MI-27 direction.
- Exactly one standalone MI-26 file remains in the Library Module III folder. The canonical file was read back after upload.
- No competency-level promotion. No `main`, PR, or merge.


## MI-27 — Конфликт интересов вокруг семейного капитала

- **Канонический оригинал:** GitHub `docs/psychology/dialogues/MI-27-independent-judgment-family-capital-conflicts.md`; Library `/Dasha/Module III/MI-27-independent-judgment-family-capital-conflicts.md`.
- **Состав:** полный пользовательский оригинал — исходная ситуация, консультационный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков и главный вывод.
- **Архивный статус:** один самостоятельный канонический файл MI-27 в GitHub и один в Library; краткая запись Casebook служит навигационным описанием.
- **Синхронизация:** Learning Log, Casebook и Sync Gap Register отражают полный оригинал и его проверку.
- **Компетенции:** оценка пользователя 10/10 — качественная обратная связь; повышения уровней компетенций и изменения Competency Register нет.
- **Изменения:** `main`, PR, merge и deployment не затрагивались.


## MI-28 — Семейный инвестиционный офис: наследник, супруг(а), управляющий и конфликт поколений

- **Канонический оригинал:** GitHub `docs/psychology/dialogues/MI-28-family-system-conflict-family-office-governance.md`; Library `/Dasha/Module III/MI-28-family-system-conflict-family-office-governance.md`.
- **Состав:** полный пользовательский оригинал — исходная ситуация, полный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков, главный вывод и предложение MI-29.
- **Архивный статус:** один самостоятельный канонический файл MI-28 в GitHub и один в Library; Casebook содержит только краткую навигационную запись.
- **Компетенции:** уровни не повышены; Competency Register не изменён.
- **Следующий этап:** MI-29 предложен, но не начат.

## MI-30 — Продажа семейного бизнеса: свобода собственника или предательство наследия

- **Канонический оригинал:** GitHub `docs/psychology/dialogues/MI-30-family-business-sale-legacy-stakeholders.md`; Library `/Dasha/Module III/MI-30-family-business-sale-legacy-stakeholders.md`.
- **Состав:** полный пользовательский оригинал — исходная ситуация, полный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков, главный вывод и план MI-31–33.
- **Архивный статус:** один самостоятельный канонический файл MI-30 в GitHub и один в Library; краткая запись Casebook служит навигационным описанием.
- **Компетенции:** в оригинале прямо указано «Повышение уровней не обосновано»; Competency Register не менялся.
- **Следующий этап:** MI-31 — наследник, независимый управляющий и конфликт интересов.

## MI-31 — Наследник, независимый управляющий и конфликт интересов

- **Канонический оригинал:** полный пользовательский оригинал в GitHub `docs/psychology/dialogues/MI-31-ownership-responsibility-family-loyalty-manager-independence.md`; Library `/Dasha/Module III/MI-31-heir-independent-manager-conflict-of-interest.md`.
- **Состав:** исходная ситуация, полный консультационный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков и следующий этап MI-32.
- **Синхронизация:** краткая реконструкция GitHub заменена полным оригиналом; в Library оставлен один канонический самостоятельный файл. Casebook и Learning Log обновлены; прежняя ошибочная отметка 10/10 удалена — числовой оценки в исходнике нет.
- **Компетенции:** уровни и Competency Register не менялись. Учебная симуляция, не реальный клиентский случай и не независимая супервизия.


## MI-32 — Профессиональная независимость под давлением семьи и инвестиционного совета

- **Канонический оригинал:** GitHub `docs/psychology/dialogues/MI-32-professional-independence-under-family-and-investment-council-pressure.md`; Library `/Dasha/Module III/MI-32-professional-independence-under-family-and-investment-council-pressure.md`.
- **Состав:** полный пользовательский оригинал — ситуация, полный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков и направление MI-33.
- **Архивный статус:** один самостоятельный канонический файл MI-32 в GitHub и один в Library; Casebook служит кратким навигационным описанием.
- **Оценка и компетенции:** числовая оценка пользователя в оригинале не указана; повышения уровней компетенций и изменения Competency Register нет.
- **Ограничения:** учебная симуляция, не реальный клиентский случай, независимая супервизия или клиническая аттестация.

## MI-33 — Интеграционная практика: семейный капитал, власть и конфликт интересов

- **Канонический оригинал:** GitHub `docs/psychology/dialogues/MI-33-integrated-multi-stakeholder-family-capital-conflict.md` на ветке `docs/restore-module-iii-archive-2026-11-06-current`; Library `/Dasha/Module III/MI-33-integrated-multi-stakeholder-family-capital-conflict.md`.
- **Состав:** полный пользовательский оригинал из 7 разделов — исходная ситуация, полная консультационная симуляция, саморазбор, карта системы конфликта, проверка навыков, итог Module III и дальнейшие шаги.
- **Архивный статус:** прежняя краткая реконструкция в GitHub заменена полным оригиналом; в Library создан один самостоятельный канонический файл MI-33.
- **Оценка и компетенции:** числовая пользовательская оценка в оригинале отсутствует; уровни компетенций и Competency Register не менялись.
- **Ограничения:** учебная симуляция; не реальная клиентская работа, не независимая супервизия и не стандартизированная оценка MI fidelity.


## Update — 2026-11-11: Module II and Module II-A Library reconciliation

- All six complete Module II originals from GitHub `main` were imported into `/Dasha/Module II/` as standalone Markdown lesson files. The files preserve the complete lesson bodies; no short descriptions or summaries were used as substitutes.
- The 13 complete Module II-A originals were already present in the Library under `/Dasha/psychology/lessons/`. Eleven were moved (not copied) into `/Dasha/Module II-A/`.
- Lessons 9 and 11 remain at the legacy path. The Library mutation service returned `project_library_mutation_unsupported` for both records, so no duplicate replacements were created. The source records remain available and complete.
- Verification: `/Dasha/Module II/` contains six standalone originals; `/Dasha/Module II-A/` contains eleven standalone originals; the two remaining complete Module II-A originals are still present in the legacy folder.


## Update — 2026-11-11: Module II-A Lesson 9 formatting and pointer reconciliation

- A complete formatted Lesson 9 copy was uploaded to `/Dasha/Module II-A/SITUATIONAL-THINKING-LESSON-09-CONVENIENT-VERSION-OF-EVENTS.md`. The original text was preserved; headings, tables, lists, and dialogue formatting were normalized and the scraper fragment `Annual Reviews+2` was removed.
- The target Library file was fetched back and compared with the GitHub Lesson 9 file on PR #7 branch `docs/restore-module-iii-archive-2026-11-06-current`; the full texts match exactly (10,576 characters). The Psychology README on that branch already links to the canonical filename.
- Historical note (2026-11-11, superseded): at the time of the original formatting update, the old Project-linked Lesson 9 and Lesson 11 records were still present. The user subsequently removed both; neither legacy attachment appears in the current Library inventory.
- Current count: 12 full lessons in `/Dasha/Module II-A/`; 13/13 unique lesson texts remain available; one redundant Lesson 9 attachment is unresolved.
- The private Dasha Assistant plugin was updated to v0.3.9 with an explicit pointer to the new Library path and the GitHub PR branch. No GitHub merge was performed.

## Update — 2026-11-11: Module II-A Lesson 11 formatting and pointer reconciliation

- Uploaded the complete formatted Lesson 11 to `/Dasha/Module II-A/SITUATIONAL-THINKING-LESSON-11-MULTIPLE-SIDES-OF-PRESSURE.md`. The full source was preserved; Markdown headings, dialogue labels and the comparison table were normalized, and the extraction-only fragment `souryokomon.com` was removed.
- Updated the matching GitHub file on PR #7 head branch `docs/restore-module-iii-archive-2026-11-06-current`; readback verified exact parity with the Library target file (11,287 characters). No merge or `main` update was performed.
- Historical status at the time of the original Lesson 11 update: the old Lesson 9 and Lesson 11 Project-linked records were still present. The user subsequently removed both; neither legacy attachment appears in the current Library inventory.
- `/Dasha/Module II-A/` now contains all 13 canonical full lesson files.


## Reconciliation addendum — 2026-11-11

- **Module I:** both Library records in `/Dasha/Module I/` were read and compared. They are exact duplicates (35,021 extracted characters each) and match the 518-line GitHub original. The `(1)` record could not be moved to the duplicate archive because the Library API returned `project_library_mutation_unsupported`; it remains untouched and must not be deleted through an unsupported route.
- **Module II-A:** the user's removal of the legacy Project-linked Lesson 9 and Lesson 11 attachments is reflected in the current inventory. The 13 canonical lesson files remain in `/Dasha/Module II-A/`; Lessons 9 and 11 match PR #7 branch files exactly.
- **Module III:** MI-33 was confirmed by exact Library/GitHub comparison (421 lines, 22,512 extracted characters). The folder-list API's 32-item response is a listing inconsistency, not a missing lesson. MI-31 is an exact match. MI-05 has the same 100 nonblank lines and differs only in Markdown table boundary syntax; no lesson content is missing.
- **Investment-environment psychology:** GitHub has standalone Lessons 8–12 and Integration Practice 1; Library standalone mirrors are still absent. The introductory item and Lessons 2–7 are Learning Log records only. Lesson 4's original source is not available as a standalone file and must not be reconstructed. This is a documented source-availability gap, not a synchronization error that can be safely fabricated away.
- **Casebook:** Library and GitHub Casebook copies intentionally retain different historical material. The Library copy contains unique history; it must not be overwritten wholesale. A content-preserving merge remains a separate controlled task.

## Addendum — 2026-11-12: Psychology domain separation

- The full 87-entry Psychology Learning Log v5.2 is now canonical at `docs/psychology/LEARNING-HISTORY.md`. The former `docs/learning/LEARNING-LOG.md` is now a cross-domain transfer index v1.0.
- Psychology competency rows, the Psychology learning queue, and the full v1.1–v3.2 change history are now canonical at `docs/psychology/COMPETENCY-REGISTER.md`. The former central register is now a cross-domain index v1.0 with Dasha Core/general competencies.
- Neither new domain file has a Library mirror. The Library Learning Log v5.0 and Competency Register v3.1 are legacy copies and must not be presented as synchronized.
- Investment Lesson 11 remains provenance-unconfirmed; Lesson 12 is a reconstructed archival edition. Lessons 2–7 and the introductory stage have no standalone full-source files. Lesson 4's complete source was supplied in chat on 2026-11-04 but is not present as a standalone archive file.
- The current recursive Library inventory returns 33 Module III files; MI-33 is present. The earlier direct-list result of 32 is retained only as a historical listing anomaly.
- Deletion of the byte-identical Module I `(1)` Library record was attempted using its exact Library identity and rejected with `project_library_mutation_unsupported`. Both records remain untouched; no unsupported retry was made.
