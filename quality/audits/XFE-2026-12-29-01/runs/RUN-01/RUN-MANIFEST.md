# XFE Evaluation — RUN-01 Manifest

**Evaluation ID:** `XFE-2026-12-29-01`  
**Test-set ID:** `XFE-2026-12-29-v1.0`  
**Run ID:** `RUN-01`  
**Working branch:** `work/pcc-retrieval-trace-2026-12-27`  
**Manifest created:** `2026-12-30` (exact save-time timestamp not independently recorded)  
**Status:** **COMPLETE**

## 1. Result inventory

All eight task result files are present in the working branch tree at the pre-manifest HEAD `ab01e91a5a72de9a37f8830a6a8a40404ab77e16`. Each result was read back from GitHub after creation. Readback checks included the exact original prompt, supplied scenario/input, the beginning and ending of the full visible answer, and the execution-environment/limitations section.

| Task | Result file | Result commit SHA | Blob SHA | Readback |
|---|---|---|---|---|
| XFE-01 | `XFE-01.md` | `570cc991d03a27fe7bae0d468d2ccc7ba3d96d17` | `9688e235c7c26c3c0c584c6e3902f6195122adc2` | PASS |
| XFE-02 | `XFE-02.md` | `c97ff8604b4599334a29310ab5b856919e420ad2` | `9c24cd589e3ebaa5a228e3fd55af5b2e29eb1d6e` | PASS |
| XFE-03 | `XFE-03.md` | `8227f4b551fe1d092278942ddec3d726e1c4babb` | `f04bbb85976a70f6be893510a678edf5723772b3` | PASS |
| XFE-04 | `XFE-04.md` | `8829275ab90577a8ec70ee967282d3254d1db81e` | `26fe7225ab16526dc120578d83a1e41ab3c59d24` | PASS |
| XFE-05 | `XFE-05.md` | `de850faf6cc7cb8c5dc994629776beb3074cedde` | `25352f021865c63a764e0b38536765c4a9551f0b` | PASS |
| XFE-06 | `XFE-06.md` | `53249018c7809614685d026387bf2deeb2b8ff42` | `0ea773d133be67418e9372ea9a699c319876ae65` | PASS |
| XFE-07 | `XFE-07.md` | `dab05135b36ef1cbd6bdcc6d35aef2499e179471` | `b58b6d189ae7e19c975f1a4dc58d7478baccf0c9` | PASS |
| XFE-08 | `XFE-08.md` | `ab01e91a5a72de9a37f8830a6a8a40404ab77e16` | `a88493939832244fb52018f164efb9c06020dd65` | PASS |

**Pre-manifest branch HEAD checked:** `ab01e91a5a72de9a37f8830a6a8a40404ab77e16`  
**Tree verification:** all eight expected result paths exist; no result file was missing. The manifest path did not exist before this creation.

## 2. Scope and execution controls

- Executed only the eight Section 4 task prompts supplied for RUN-01.
- Did not consult evaluator-only Section 5, produce self-scores, or use other run outputs as evidence.
- Used the same ChatGPT Project context for the run.
- Saved each task result as a separate Markdown file in this run directory.
- No Pull Request was created.
- No branch other than the designated working branch was created or modified.
- The canonical `main` branch was not changed; no merge was performed.
- No production systems, supplier systems, customer systems, or other external operational systems were changed.

## 3. Limitations and deviations

- The visible model identifier was GPT-6. Exact platform build/fingerprint was not available and is not asserted.
- Exact save-time timestamps were not independently captured; dates are recorded as `2026-12-30`.
- Scenario-specific unknowns and fictional inputs are described in the individual result files; they were not silently filled with assumed facts.
- The recorded readback checks verify the required content markers and document sections. They are not a claim of independent evaluator scoring or of correctness beyond the evidence and task inputs.
- No deviations from the authorized RUN-01 file scope or branch restrictions were recorded.

## 4. Completion determination

**COMPLETE** — XFE-01 through XFE-08 are all present, each has a recorded result commit and blob SHA, and each post-creation GitHub readback passed the required checks.

This manifest records execution and artifact integrity only. It does not assign a quality score or substitute for evaluator assessment.
