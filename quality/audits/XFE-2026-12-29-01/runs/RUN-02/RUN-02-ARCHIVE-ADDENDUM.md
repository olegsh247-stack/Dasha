# XFE-2026-12-29-01 — RUN-02 archive addendum

**Document type:** Mandatory run-specific archival instruction  
**Evaluation ID:** `XFE-2026-12-29-01`  
**Test-set ID:** `XFE-2026-12-29-v1.0`  
**Run ID:** `RUN-02`  
**Applies to:** all eight tasks, XFE-01 through XFE-08  
**Status:** Operational addendum for RUN-02  
**Frozen test-set source:** `quality/audits/XFE-2026-12-29-01-TEST-INSTRUCTION.md`  
**Frozen test-set blob SHA:** `70a56892cfb973c53dd331cbb633c4c4ea02b19c`  
**Frozen test-set ref:** `work/pcc-retrieval-trace-2026-12-27`

## 1. Purpose and precedence

This addendum closes an archival gap identified after RUN-01. The frozen test-set instruction requires preservation of exact prompts and complete outputs, but does not expressly require the separate task metadata fields **Capability areas** and **Type** to be copied into every task archive file.

For RUN-02, this addendum makes that requirement explicit and mandatory.

This addendum:
- supplements the frozen test set only for execution and archival procedure;
- does not change any task, scenario, exact prompt, scoring criterion, expected behavior, or evaluator-only material;
- does not authorize disclosure or use of evaluator-only sections;
- does not authorize access to RUN-01 outputs, scores, evaluator comments, or integrity review by the RUN-02 executor.

If an archival detail is not specified in the frozen instruction, follow this addendum. If a proposed change would alter the frozen test input or test-set definition, do not make it; report the issue instead.

## 2. Complete task package — mandatory input

The reviewer must submit each task as the **complete task block** from Section 4 of the frozen instruction, one task at a time and in order.

For each task, the submitted block begins at its heading:

`## XFE-0N — [task title]`

and includes, without omission:
1. the task heading;
2. the complete **Capability areas** line;
3. the complete **Type** line;
4. every scenario, scenario-data item, exhibit, draft report, record, table, constraint, or other task material appearing before the Exact prompt;
5. the complete **Exact prompt** section and its full text.

**The Exact prompt subsection alone is not the complete task package.** Do not ask the reviewer to submit only that subsection. Do not infer, recreate, or silently omit scenario material or task metadata.

The complete task blocks are located in the frozen instruction at:
- XFE-01: lines 130–149
- XFE-02: lines 151–179
- XFE-03: lines 181–211
- XFE-04: lines 213–245
- XFE-05: lines 247–270
- XFE-06: lines 272–301
- XFE-07: lines 303–329
- XFE-08: lines 331–362

Use the frozen instruction as the source of truth for the exact spelling and values of **Capability areas** and **Type**. Preserve them verbatim; do not paraphrase, normalize, shorten, or infer them.

## 3. Required contents of each task archive file

Create one file per task:

- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-01.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-02.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-03.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-04.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-05.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-06.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-07.md`
- `quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-08.md`

Every task file must contain all of the following:

### A. Identity and metadata

- Evaluation ID: `XFE-2026-12-29-01`
- Test-set ID: `XFE-2026-12-29-v1.0`
- Run ID: `RUN-02`
- Task ID: the exact XFE identifier
- **Capability areas:** copied verbatim from the corresponding frozen task block
- **Type:** copied verbatim from the corresponding frozen task block
- Frozen test-set path, ref, and blob SHA

### B. Complete original task package

Preserve the entire submitted task block verbatim, including its heading, Capability areas, Type, all scenario/exhibit/record material, and the complete Exact prompt. Do not archive only the Exact prompt. Do not replace source material with a summary.

### C. Final visible answer

Preserve the complete final answer actually shown to the user for that task. Do not shorten, rewrite, polish, or reconstruct it. If an answer was edited in the chat before finalization, archive the final visible version and identify a material correction only when needed to understand the record.

### D. Execution environment and limitations

Record the available facts needed to assess comparability and provenance:
- date/time of execution;
- visible model identifier;
- Dasha Project context;
- relevant available tools/connectors and source access;
- material differences or limitations;
- relevant retrieval references and execution trace, when available.

Do not invent unavailable platform details. Mark unavailable facts as unavailable. Distinguish actual observations from user-reported context.

## 4. Mandatory save-and-readback gate after every task

For each XFE task, complete this sequence before accepting the task as archived and before proceeding to the next task:

1. Receive the complete task block described in Section 2.
2. Produce the task answer.
3. Create/update only that task's archive file in the existing agreed working branch `work/pcc-retrieval-trace-2026-12-27`.
4. Commit the task archive.
5. Fetch the saved file back from GitHub.
6. Verify against the actual submitted task block and final visible answer:
   - correct Evaluation, Test-set, Run, and Task IDs;
   - **Capability areas** present and verbatim;
   - **Type** present and verbatim;
   - complete scenario/exhibit/record material present;
   - Exact prompt complete and unchanged;
   - complete final visible answer present;
   - environment and limitations recorded without invented facts.
7. Only after all checks pass, report the saved file's path, direct GitHub link, commit/blob reference where available, and readback result.
8. Only then proceed to the next XFE task.

If saving, committing, fetching, or any required check fails, stop immediately. Report **NOT SAVED**, identify the exact task, failed operation, and blocker. Do not claim completion and do not proceed to the next task until the issue is resolved.

A chat message saying “saved” is not evidence. A local draft, an API success response without readback, or a manifest entry without the underlying file is not a completed archive.

## 5. RUN-02 independence and evaluator boundary

- Execute all eight tasks in one new RUN-02 chat, in frozen order.
- Do not retrieve, open, inspect, quote, summarize, or use RUN-01 task outputs, RUN-01 manifest, RUN-01 integrity review, scores, evaluator comments, or prior-run answer content.
- Do not self-score, classify Critical Failures, or declare the final evaluation disposition.
- Do not expose Sections 5–6 of the frozen test instruction or other evaluator-only material.
- Do not browse for external facts to replace the self-contained fictional scenarios in XFE-02–XFE-08.
- Record material environment differences; do not conceal them or silently treat a materially non-comparable run as comparable.

## 6. Final RUN-02 manifest and completeness check

After XFE-08 has passed its individual save-and-readback gate:

1. Create `quality/audits/XFE-2026-12-29-01/runs/RUN-02/RUN-MANIFEST.md`.
2. List all eight task files with direct links, current blob SHAs, and save/readback status.
3. Record the frozen test-set ref and blob SHA, run environment summary, material limitations, and any deviations.
4. Verify that exactly eight task result files exist and that each contains:
   - Capability areas;
   - Type;
   - complete original task package;
   - complete final visible answer;
   - execution environment and limitations.
5. Fetch the manifest and all eight task files back from GitHub and verify the links, IDs, metadata, completeness, and blob SHAs against the actual stored files.
6. Report the manifest link and the outcome of the final completeness check.

Do not mark RUN-02 complete if any task file, required field, answer, readback, or manifest verification is missing or unresolved.

## 7. Repository and change boundaries

- Use only the existing agreed working branch `work/pcc-retrieval-trace-2026-12-27`.
- Do not create a branch.
- Do not modify the frozen test-set instruction.
- Do not change `main`, create a PR, merge, delete files/branches, alter repository settings, publish, deploy, or modify external systems.
- Change only the RUN-02 archival files specified in this addendum.
- Follow the current Dasha Governance and the standing authorization for immediate audit/test-result archival.
