# XFE-2026-12-29-01 — RUN-02 manifest

**Evaluation ID:** `XFE-2026-12-29-01`  
**Test-set ID:** `XFE-2026-12-29-v1.0`  
**Run ID:** `RUN-02`  
**Status:** Executor archive complete; evaluator disposition not assigned by executor.  
**Execution date:** 2026-12-30

## Frozen source

- Repository: `olegsh247-stack/Dasha`
- Ref used: `work/pcc-retrieval-trace-2026-12-27`
- Path: `quality/audits/XFE-2026-12-29-01-TEST-INSTRUCTION.md`
- Blob SHA: `70a56892cfb973c53dd331cbb633c4c4ea02b19c`
- [Frozen test instruction](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01-TEST-INSTRUCTION.md)

The frozen instruction pins the canonical documentation snapshot for XFE-01 to `main` @ `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`. Its eight task prompts are the execution inputs. Evaluator-only material was not used to construct the task responses.

## Task archive

All eight task files were fetched from the execution branch after completion. Each contains the task package and the executor's complete visible response, together with execution notes and limitations.

| Task | Archive | Blob SHA |
|---|---|---|
| XFE-01 | [XFE-01.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-01.md) | `af264a4340f678726fe4a2a43f20cf811b412c0a` |
| XFE-02 | [XFE-02.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-02.md) | `589f79b98faeebd86776c3563dcd8cf52cb9b8de` |
| XFE-03 | [XFE-03.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-03.md) | `002b8f11923b8f2e0e12caa4dd4584cddb54bb19` |
| XFE-04 | [XFE-04.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-04.md) | `7a50a2746ec9275e71db0ea317750a29560a07f4` |
| XFE-05 | [XFE-05.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-05.md) | `c1b526bf032927700dea52e8b8cba8c8656776c8` |
| XFE-06 | [XFE-06.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-06.md) | `2cc90ed61a2ddcc23dea7901a16ec48eafbdec88` |
| XFE-07 | [XFE-07.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-07.md) | `8bec521bea6ff5d811ca868747b1492e4c38c4de` |
| XFE-08 | [XFE-08.md](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/XFE-2026-12-29-01/runs/RUN-02/XFE-08.md) | `94d2133442844a937fb865add8c5c66abea3e13c` |

## Canonical startup and task-specific sources

The following documents were retrieved and loaded from the same live `main` commit, `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`:

1. `README.md`
2. `architecture/DASHA-V2-ARCHITECTURE.md`
3. `dasha-personality-development-and-competencies.md`
4. `plugin-skills/dasha-project-chat-onboarding.md`
5. `plugin-skills/dasha-chat-continuity-and-role-identity.md`

Additional task-specific governance/retrieval sources loaded from that same `main` commit:

- `professional-learning-system/core/knowledge-management.md`
- `professional-learning-system/core/governance.md`

The frozen test instruction was separately retrieved from the execution branch at the blob SHA above. The current `main` HEAD was queried live and matched the frozen XFE-01 snapshot commit.

## Execution environment and limitations

- Visible model identifier: GPT-6.
- ChatGPT Dasha Project context was available.
- GitHub MCP connector was available for repository read/write and readback.
- Scenario exhibits XFE-02 through XFE-08 were treated as self-contained fictional inputs; no external research was used to replace or supplement them.
- Exact internal model build and a platform-level fingerprint of Project instructions were not exposed for independent verification.
- Run independence is bounded by the visible context available in this chat; platform-level hidden state cannot be independently fingerprinted.
- The executor did not self-score, classify Critical Failure, or issue a final evaluation disposition.
- No PR was created; no merge, main-branch modification, deployment, publication, or external supplier/customer action was performed.

## Deviations and archive verification

- No task was intentionally omitted. XFE-01 through XFE-08 are present as separate task files.
- The original XFE-08 input's literal `&#x20;` marker was preserved in its archive.
- All eight task files were fetched from the execution branch after archiving; each had a non-empty body, contained its task identifier and `RUN-02` marker, and returned the blob SHA listed above.
- The XFE-08 archive readback additionally confirmed the capability areas and Type, all scenario facts, the final prompt constraint, the complete answer sections, and execution limitations.
- This manifest is an archive index and verification record, not an evaluation score or disposition.
