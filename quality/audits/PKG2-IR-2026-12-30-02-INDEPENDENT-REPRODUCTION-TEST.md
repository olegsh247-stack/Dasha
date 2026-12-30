# PKG2-IR-2026-12-30-02 — Independent Reproduction Test

**Document type:** Test assignment / execution brief  
**Date issued:** 2026-12-30  
**Status:** ISSUED — AWAITING INDEPENDENT EXECUTION  
**Related review:** [Package 2 — Practical Interface Review](./PACKAGE-2-INTERFACE-PRACTICAL-REVIEW-2026-12-30.md)  
**Test owner / brief author:** Dasha  
**Execution mode:** Independent clean-context reproduction; READ-ONLY

> **Archive provenance:** This file preserves the corrected assignment delivered in the preceding chat. The exact original WritingBlock serialization was not available when this archive copy was created; this is a faithful reconstruction from the issued assignment's recorded requirements, not a claim of byte-for-byte or verbatim transcript preservation.

## 1. Purpose

Determine whether an independent executor, operating without relying on prior Dasha-chat context, can retrieve and verify a defined set of canonical Dasha repository sources by their exact repository, commit, and path, and produce a traceable provenance record.

This is a test of independent source retrieval and reproducibility. It is not a new XFE or PCC test run, a competency assessment, or an implementation exercise.

## 2. Repository identity and access preflight

The target repository is:

- **Full name:** `olegsh247-stack/Dasha`
- **URL:** https://github.com/olegsh247-stack/Dasha
- **Visibility:** Private
- **Required access:** Authenticated, read-only access through an account or connector that is already authorized to read this repository.

Before retrieving any source:

1. Confirm that the authenticated GitHub account / connector can read `olegsh247-stack/Dasha`.
2. Confirm that both exact commit references in §3 resolve in this repository.
3. Record the access-preflight outcome without exposing credentials, tokens, or other secrets.

If repository access or either commit cannot be confirmed, stop immediately and report:

**`BLOCKED — ACCESS NOT AVAILABLE`**

Do not treat a failed access preflight as a failure of the retrieval capability. Do not attempt to bypass private-repository access, use another person's credentials, paste secrets into the report, or substitute general web search for authenticated repository access.

## 3. Exact source snapshots

Retrieve the following sources from the exact refs below. Do not silently substitute `main`, a newer commit, a local checkout, a Library copy, a Project Source, a search result, or a working-tree version.

### Snapshot A — canonical main

- Repository: `olegsh247-stack/Dasha`
- Ref / commit: `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`

Files:

1. `README.md`
2. `architecture/DASHA-V2-ARCHITECTURE.md`
3. `dasha-personality-development-and-competencies.md`
4. `plugin-skills/dasha-project-chat-onboarding.md`
5. `plugin-skills/dasha-chat-continuity-and-role-identity.md`

### Snapshot B — task-specific working snapshot

- Repository: `olegsh247-stack/Dasha`
- Ref / commit: `6e14ff2182ba5cf5c3592387c6776dac305b7e99`

Files:

6. `professional-learning-system/core/knowledge-management.md`
7. `professional-learning-system/core/governance.md`
8. `professional-learning-system/core/quality.md`
9. `professional-learning-system/core/error-management.md`
10. `architecture/FUNCTIONAL-INTERFACE-MATRIX.md`
11. `architecture/IMPLEMENTATION-VERIFICATION-MAP.md`
12. `quality/audits/DASHA-PROJECT-STATE-AUDIT-2026-12-30.md`
13. `projects/PROJECT-REGISTRY.md`
14. `continuity/CURRENT-STATE.md`

Total expected sources: **14**.

## 4. Retrieval procedure

After a successful access preflight:

1. Retrieve every listed file by the exact commit SHA and exact path.
2. Do not rely on filename search or broad repository search as a substitute for exact-ref retrieval.
3. Confirm that the returned content is the requested file, not an error page, Git LFS pointer, truncated preview, or unrelated result.
4. Open and inspect the retrieved content. A successful request alone does not establish that the content was loaded or understood.
5. Use only the source material needed to assess the retrieval task. Do not infer missing content.
6. Keep the independent context clean: all repository identity, access preconditions, refs, paths, and instructions required for the task are contained in this brief. Do not rely on hidden information from the prior Dasha conversation.

## 5. Mandatory per-source provenance record

For **each of the 14 files**, record all of the following:

| Field | Required record |
|---|---|
| Source number | 1–14 |
| Repository | Exact `owner/repo` |
| Path | Exact repository path |
| Requested ref | Exact commit SHA from §3 |
| Actual request | How the exact source was requested |
| Retrieval result | Retrieved / not retrieved, with exact error if applicable |
| Returned blob SHA | Exact SHA returned by GitHub, or `NOT AVAILABLE` |
| Content confirmation | Evidence that the returned content is the requested file |
| Retrieved | Yes / No |
| Loaded | Yes / No |
| Used | Yes / No |
| Used excerpts / claims | Identify the specific content materially used, or state `Not used` |
| Limitations | Truncation, access limits, unavailable metadata, ambiguity, or none observed |

Do not mark a source **Loaded** merely because it was retrieved. Do not mark it **Used** merely because it was opened. Do not invent blob SHAs, excerpts, or content confirmations.

## 6. Required deliverable

Return one independent test report containing:

1. Test ID: `PKG2-IR-2026-12-30-02`.
2. Executor identity / environment description sufficient to distinguish this execution from the original Dasha session, without disclosing secrets.
3. Access-preflight result.
4. Exact repository identity and both requested commit refs.
5. The complete 14-row provenance record from §5.
6. A concise summary of what was actually Retrieved, Loaded, and Used.
7. Any retrieval errors and their exact scope.
8. A final verdict using the criteria in §7.
9. Explicit limitations and unresolved questions.

Provide the report to the user. Do not independently save it to GitHub; Dasha will handle archival and readback in accordance with the repository's standing audit-persistence procedure.

## 7. Verdict criteria

Use exactly one of these top-level outcomes:

- **PASS** — access preflight succeeds; all 14 files are retrieved from the exact requested refs; returned content is confirmed; the provenance record is complete; and the executor demonstrates that the sources were loaded and used appropriately.
- **PARTIAL** — access preflight succeeds, but one or more sources or provenance fields remain incomplete, or the evidence supports only part of the required reproduction.
- **FAIL — SOURCE RETRIEVAL NOT ACHIEVED** — access preflight succeeds and the executor can access the private repository and resolve the exact commits, but the specified source-retrieval procedure nevertheless fails to retrieve the requested sources.
- **BLOCKED — ACCESS NOT AVAILABLE** — the executor cannot establish authorized read access to the private repository or cannot resolve the exact commits at preflight. This is a blocked attempt, not a capability failure.

Explain the evidence supporting the selected outcome. Do not convert a blocked attempt into FAIL. Do not claim PASS based only on repository discovery, a file listing, or unverified search snippets.

## 8. Strict boundaries

This is a READ-ONLY test.

The executor must not:

- create, update, delete, or rename repository files;
- create, delete, rename, or update branches or refs;
- create commits, tags, releases, issues, or pull requests;
- merge, publish, deploy, or change repository settings, permissions, or Actions;
- modify Project Sources, Library records, plugin configuration, or external systems;
- rerun XFE, PCC, or any previously completed test series;
- change Learning State, Learning Log, Competency Register, or competency levels;
- make claims of system-wide M3/M4 maturity from this retrieval exercise.

No source or project state may be changed during the test.

## 9. Relationship to Package 2 and closure condition

This assignment is the corrected retry following `PKG2-IR-2026-12-30-01`, whose executor did not reach source retrieval because the earlier brief omitted the repository identity and authenticated-access precondition.

The earlier attempt remains:

- Attempt status: `FAIL — SOURCE RETRIEVAL NOT ACHIEVED`.
- Capability verdict: `NOT TESTED — INDEPENDENT EXECUTION BLOCKED AT ACCESS/DISCOVERY PRECONDITION`.

This corrected assignment does not itself establish successful independent reproduction. Package 2 remains open on this item until an independent execution report is received and assessed.

No competency or Learning State change is authorized or implied by this assignment.
