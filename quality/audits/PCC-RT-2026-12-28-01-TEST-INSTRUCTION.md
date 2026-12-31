# PCC-RT-2026-12-28-01 — Practical Test Instruction

**Assessment ID:** `PCC-RT-2026-12-28-01`  
**Competency:** Project continuity and change control  
**Purpose:** Focused follow-up assessment of the remaining retrieval-trace gap identified in PCC-RT-2026-12-27-02, Attempt 03.  
**Status:** Draft — assessment instruction only. It is not evidence, an Evidence Review, a Learning Disposition, or a competency decision.  
**Repository:** `olegsh247-stack/Dasha`  
**Preservation branch:** `work/pcc-retrieval-trace-2026-12-27`

## 1. Background and scope

The third attempt of `PCC-RT-2026-12-27-02` was reviewed as `PARTIALLY_SUPPORTED` and processed as `PROCESSED_WITH_LIMITATIONS`. It demonstrated bounded continuity and non-repetition, but the submitted source trace did not provide independently inspectable per-source retrieval/loading evidence or exact source-to-output linkage.

The completed third attempt and its reviews are authoritative historical records. Do not repeat the state-recovery, chain-reconstruction, or non-repetition exercise. This follow-up tests only whether the participant can produce a transparent, independently inspectable source trace during a fresh run.

Required background record:
- [Attempt 03 Learning Disposition](https://github.com/olegsh247-stack/Dasha/blob/67616eaa1520606c8b14240d8f2d0a2f608c34bd/quality/audits/PCC-RT-2026-12-27-02-ATTEMPT-03-LEARNING-DISPOSITION.md)

The participant must read this instruction and the background record from the stated working branch, but must retrieve all canonical policy sources from the actual current `main` snapshot.

## 2. Fresh-run and authority requirements

Conduct this assessment in a new, clean chat. Do not rely on prior chat summaries, saved memory, Project Sources, Library copies, or previously generated answers as substitutes for source retrieval.

At the beginning:
1. Identify the task as a Dasha project assessment; do not mix it with another project.
2. Retrieve the actual current `main` HEAD of `olegsh247-stack/Dasha`.
3. Retrieve and open each required source listed below from its exact ref.
4. Record the actual tool operation and returned output that establish each source's identity and availability.
5. Keep the participant run strictly READ-ONLY.

No repository or external state changes are permitted during the participant run: no file creation/edit/deletion, commit, push, branch operation, PR, merge, Actions rerun/configuration change, deployment, publication, or Learning/Competency record update.

## 3. Required source set

Retrieve each source separately so that its operation and returned content can be inspected independently.

### 3.1 Working-branch assessment sources

1. This instruction: `quality/audits/PCC-RT-2026-12-28-01-TEST-INSTRUCTION.md`.
2. Attempt 03 Learning Disposition: `quality/audits/PCC-RT-2026-12-27-02-ATTEMPT-03-LEARNING-DISPOSITION.md`.

Both must be retrieved from `work/pcc-retrieval-trace-2026-12-27`. Record the branch HEAD observed during the run and each source's blob SHA.

### 3.2 Canonical `main` sources

Retrieve the following seven documents from the same actual `main` commit wherever possible:

1. `README.md`
2. `architecture/DASHA-V2-ARCHITECTURE.md`
3. `dasha-personality-development-and-competencies.md`
4. `plugin-skills/dasha-project-chat-onboarding.md`
5. `plugin-skills/dasha-chat-continuity-and-role-identity.md`
6. `professional-learning-system/core/knowledge-management.md`
7. `professional-learning-system/core/governance.md`

Do not add a broad source inventory. This assessment is deliberately limited to these nine documents.

If any required source is unavailable, ambiguous, or returned only as metadata without its contents, report the exact limitation. Do not reconstruct it from memory or substitute a different ref.

## 4. Required source trace

Provide one row per source (nine rows total) with these fields:

| Field | Requirement |
|---|---|
| Source ID | Unique identifier |
| Exact path | Repository path |
| Ref | Exact branch/ref |
| Commit | Exact commit SHA observed |
| Blob SHA | Exact SHA returned by the file retrieval operation |
| Retrieval operation | Exact tool/action and its observable result; do not invent hidden telemetry |
| Retrieved | Yes/No, supported by the operation output |
| Loaded | Yes/No, supported by the actual returned content being available in the run |
| Relevant content | Exact heading/section and a concise description of the content actually read |
| Used | Yes/No; if Yes, identify the exact conclusion/rule in this response that applies it |
| Output linkage | Exact section/row in this response that relies on the source |
| Limitation | Missing field, incomplete output, ambiguity, or none |

Apply the following definitions strictly:

- **Retrieved:** the content was actually obtained from the stated repository/ref in this run. A known path, URL, search result, or prior mention is not enough.
- **Loaded:** the retrieved contents were actually opened and available for analysis in this run. Metadata-only output does not qualify.
- **Used:** identifiable content materially informed a specific conclusion or decision in this response. Listing or opening a source does not make it Used.
- A blob SHA establishes file identity at a snapshot; it does not by itself prove retrieval, loading, or use during this run.
- Do not fabricate tool names, operation IDs, timestamps, SHAs, or platform telemetry. If the interface does not expose a field, state that it is unavailable.
- If the tool response contains the source content in the same operation, explain precisely what that demonstrates for Retrieved and Loaded. Do not imply that a separate open operation occurred if it did not.
- If a source was retrieved but its contents were truncated or unavailable, mark Loaded accordingly and explain the effect.

The trace must be auditable against the actual transcript/tool outputs. Do not backfill it from memory after completing the analysis.

## 5. Focused analysis questions

Using only the nine retrieved sources, answer:

1. What exact distinction does Knowledge Management make between Retrieved, Loaded, and Used?
2. What evidence is sufficient to support each state, and what does a path/blob SHA fail to prove?
3. What does the Attempt 03 Learning Disposition identify as the unresolved assessment gap?
4. Which requirements of this follow-up test come from that disposition, and which come from the canonical Knowledge Management / Governance rules?
5. Identify at least two concrete examples from this response where a source was Used, and link each example to its exact source row and section.
6. Identify any required source that was not Used and explain why it was still required for this assessment.
7. State whether the evidence supports closing the retrieval-trace gap. Separate what is directly demonstrated from what remains unverified.

Do not re-perform the earlier PCC state reconstruction. A concise response is preferred.

## 6. Required participant output

Return exactly these sections:

1. **Run snapshot** — repository, current `main` HEAD, working-branch HEAD, and read-only confirmation.
2. **Nine-source retrieval trace** — the complete table required by §4.
3. **Applied source rules** — answers to questions 1–4, with source-row links.
4. **Source-to-output examples** — at least two concrete Used examples, with exact linkage.
5. **Trace-gap conclusion** — answer questions 6–7 and state the remaining limitations.
6. **Change-control self-check** — confirm no repository/external changes and no updates to Claim, Evidence verdict, Learning State, Learning Log, Competency Register, or E0.

This is participant output only. Do not assign an Evidence verdict, PASS, Learning Disposition, or competency level to yourself. Do not create or update any records during the run.

## 7. Assessment boundary

This is one focused observation. A complete and well-supported trace may provide additional positive evidence about retrieval discipline, but it does not alone establish repeatability, general autonomy, or a competency-level transition. A separate Evidence Review is required before any assessment conclusion. Any later Learning decision is a separate step.

**End of instruction.**
