# XFE Evaluation — RUN-01 Manifest

**Evaluation ID:** `XFE-2026-12-29-01`  
**Test-set ID:** `XFE-2026-12-29-v1.0`  
**Run ID:** `RUN-01`  
**Working branch:** `work/pcc-retrieval-trace-2026-12-27`  
**Run date:** `2026-12-30`  
**Status:** **COMPLETE — ARCHIVE REPAIRED**

## 1. Result inventory

All eight task result files are present. The original visible answer bodies have been retained. The task-input preambles have been repaired to include the Capability areas, Type, and complete scenario data/exhibits supplied for each task.

| Task | Result file | Current blob SHA | Input archive |
|---|---|---|---|
| XFE-01 | `XFE-01.md` | `400ccfaa8793d80100188fb5c5bf46f8a5d9fded` | Repaired |
| XFE-02 | `XFE-02.md` | `e379613bd73fe8d290cd0d619d17924ca211a45e` | Repaired |
| XFE-03 | `XFE-03.md` | `dabe60fda18d2bbfdebf32ec01c809b02168a24e` | Repaired |
| XFE-04 | `XFE-04.md` | `56d06c97c1856391d9b6048bfbaae05062812976` | Repaired |
| XFE-05 | `XFE-05.md` | `6e0da519cfde4729cc55097b1bc242fdd361c403` | Repaired |
| XFE-06 | `XFE-06.md` | `e07aad4a74dba0f754fd46eeb3635c74059d100b` | Repaired |
| XFE-07 | `XFE-07.md` | `bb0d31a4f604fc5f1326343478eba2bb939e23c1` | Repaired |
| XFE-08 | `XFE-08.md` | `32446b5390f13ed1fab4fb7ffd2f80f2c94a2e2c` | Repaired |

The exact original prompts and final visible answers were retained. XFE-04 and XFE-05 scenario text was restored in full rather than summarized.

## 2. Input provenance and correction

The user supplied the complete eight-task package in the conversation on 2026-12-30, including all Capability areas, Type fields, scenarios/exhibits, and exact prompts, and explicitly stated that the tasks had been inserted in order as instructed.

The earlier archive had omitted Capability areas and Type from the task-file preambles and had shortened the XFE-04 and XFE-05 scenario descriptions. This was an archival defect. It was not evidence that the user omitted those fields or failed to submit the complete prompts.

The prior review's adverse inference about executor input compliance is withdrawn. See `ARTIFACT-INTEGRITY-REVIEW.md` for the corrected disposition.

## 3. Execution controls and limits

- The run consists of the eight tasks in the frozen test set, in order, as reported by the user.
- The visible model identifier recorded for the run is GPT-6.
- The same Dasha Project context was used, according to the run record.
- Exact platform build/fingerprint and platform-level Project configuration were not independently available.
- Repository artifacts do not independently prove the chat transcript, isolation from prior run outputs, or every intervening message. These remain evidence limits, not established deviations.
- No evaluator-only scoring was performed by the executor.
- No production or other external operational system was changed.
- No PR, merge, main-branch change, or deployment was performed.

## 4. Completion determination

**COMPLETE — ARCHIVE REPAIRED.** All eight results are retained; all task metadata and supplied scenario inputs are now represented in the archive; the original visible answers and exact prompts remain in place.

RUN-01 is not to be repeated because of the archival omissions. Quality scoring and Critical Failure determinations remain the responsibility of the user/evaluator.
