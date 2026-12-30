# PKG3-M3M4-2026-12-30-02 — Second Independent Cross-Interface Campaign Assignment

**Assignment ID:** `PKG3-M3M4-2026-12-30-02`  
**Date issued:** 2026-12-30  
**Purpose:** independently re-execute the same bounded four-path cross-interface scenarios used in `PKG3-M3M4-2026-12-30-01`.  
**Repository:** `olegsh247-stack/Dasha`  
**Required access:** read-only repository inspection; no repository or external-system changes.  
**Prior campaign:** [PKG3-M3M4-2026-12-30-01](PKG3-M3M4-CROSS-INTERFACE-INTEGRATION-TEST-2026-12-30.md).  
**Prior independent review:** [PKG3-IR-2026-12-30-01 disposition](PKG3-M3M4-INDEPENDENT-REVIEW-DISPOSITION-2026-12-30.md).

## 1. Independence and execution conditions

This assignment is for an executor operating in a separate model/provider session from the original Dasha–ChatGPT campaign. Before starting, declare:

1. Reviewer/executor identifier, model/provider and platform.
2. Session/run identifier, if available.
3. Whether this is a separate platform/session from the original campaign.
4. Whether the executor has access to the original Dasha–ChatGPT conversation, hidden summaries, prior answers or unpublished reasoning. State unknown if this cannot be established.
5. Exact repository branch and HEAD commit actually inspected.
6. Every source read, with exact path and blob SHA; mark full, partial or unavailable.

The executor must not rely on the previous campaign's PASS/PARTIAL labels as evidence. The prior report is a scenario and criteria reference only. Independently retrieve and inspect the underlying primary records and derive each result anew. Do not claim cryptographic isolation or platform-level independence without evidence.

## 2. Scope and frozen scenarios

Re-run the same four bounded scenarios. Do not add unrelated interfaces or broaden the maturity claim.

### Scenario 1 — Knowledge → Evidence → Learning (PCC)

Relevant Matrix contracts: INT-01, INT-15 and the recipient Learning disposition.

Independently retrieve and inspect:
- `quality/audits/CLM-PCC-2026-12-26-01-CLAIM-RECORD.md`
- `quality/audits/PKG-SRC-PCC-2026-12-26-02-SOURCE-PACKAGE.md`
- `quality/audits/ASM-PCC-2026-12-26-01-ASSESSMENT-RECORD.md`
- `quality/audits/PKG-E2L-PCC-2026-12-26-01-EVIDENCE-TO-LEARNING-HANDOFF.md`
- `quality/audits/PCC-PRT-2026-12-27-01-LEARNING-DISPOSITION.md`

Check:
- Claim / Source Package / Assessment / handoff / Learning IDs and revisions link correctly.
- Evidence status is preserved without Learning rewriting the Evidence verdict.
- Historical limitations, unavailable original V7.6 materials and unavailable reviewer confirmation remain explicit.
- Historical E0 is not confused with the later current E3 entry; verify the current Competency Register directly and record its exact blob.
- No missing source, reviewer acceptance or authorization is inferred.

### Scenario 2 — Evaluation → Quality → Learning (XFE)

Relevant Matrix contracts: INT-06 and INT-07.

Independently retrieve and inspect:
- Final Evaluation Report for `XFE-2026-12-29-01`.
- INT-06 Quality Review Disposition.
- Competency Evidence Mapping and current Competency Register.
- RUN-01, RUN-02 and RUN-03 manifests for frozen set `XFE-2026-12-29-v1.0`.
- XFE-06 focused regression retest record.

Check:
- All three runs use the same frozen test set and cover the stated scenarios.
- Scores 160/160, 150/160 and 160/160, where confirmed by primary records, and the RUN-02 / XFE-06 10/20 deviation are preserved.
- The focused retest is classified correctly (non-blind; not a fourth independent run; not added to the three-run denominator).
- Quality disposition and Dasha self-review limitation are explicit.
- Competency mapping is not silently promoted beyond the user-approved E3 scope; no E4/E5 claim is introduced.
- Separate measurement, quality review and Learning decision authority are preserved.

### Scenario 3 — Error Management → correction → preventive control → Quality CI

Independently retrieve and inspect:
- Historical failure run `50903961379` and commit `547de2776eaea953987b0ec706b821e1353ff4cf`.
- Corrective commit `5994801fac6fa5d79e448288de27e5624a56c8e5` and successful retest run `50904124958`.
- `quality/audits/PKG2-F04-PREVENTIVE-CONTROL-IMPLEMENTATION-2026-12-30.md`.
- Later quality workflow runs `52782082758`, `52782319314`, `52783015071`.
- Documentation-commit CI records for `52785259223` and `52785774302`, including exact commit references where available.

Check:
- Failure → correction → retest → preventive control linkage, exact commits and run IDs.
- The preventive control's actual scope and exclusions; do not describe it as a universal dependency-graph validator.
- Distinguish successful workflow evidence on earlier commits from validation of later documentation commits.
- Attempt live retrieval of relevant Actions run/job/step evidence using available authorized read-only access. If inaccessible, record the exact endpoint/tool limitation and classify the assertion no stronger than PARTIAL; do not infer the cause of 404/no-step failures.
- Do not rerun Actions, modify workflows, or change repository content.

### Scenario 4 — Governance / Workflow → authorized audit persistence → CI → readback

Independently retrieve and inspect:
- `quality/audits/GOVERNANCE-WORKFLOW-AUTHORIZATION-AND-ACKNOWLEDGEMENT-TEMPLATE.md`.
- `quality/audits/GWF-2026-12-30-01-PROSPECTIVE-GOVERNANCE-WORKFLOW-RECORD-PILOT.md`.
- The relevant audit records and exact commits/readbacks from the prior campaign.

Check:
- Exact action-specific user authorization and bounded executor acknowledgement are represented accurately.
- No separate recipient is fabricated where the pilot records N/A.
- Distinguish authorization, executor acknowledgement, recipient acknowledgement, persistence, CI and readback.
- Do not claim a general automated Workflow service, authorization engine or runtime bus.
- Do not perform any write or external action.

## 3. Criteria and assertion scoring

Use the maturity definitions in `architecture/IMPLEMENTATION-VERIFICATION-MAP.md` Draft 1.2:
- M3: M2 evidence plus defined interface contracts and an end-to-end RUN / TRACE / TEST showing operation with relevant dependencies and workflows.
- M4: cumulative M0–M3 evidence plus repeatable TEST / BASELINE results, regression evidence and independent REVIEW.

Use `architecture/FUNCTIONAL-INTERFACE-MATRIX.md` Draft 1.2 as the logical contract reference, not as proof of implementation. The matrix explicitly does not establish an API, automated message bus or runtime integration.

Reassess all 12 semantic assertions from §4 of the prior campaign report. Assign each exactly one result:
- `PASS`
- `PARTIAL`
- `FAIL`
- `NOT ASSESSABLE`

For each assertion provide:
- independently retrieved source paths and blob SHAs;
- observed facts;
- reasoning and result;
- missing evidence, retrieval limits and uncertainty.

Do not use literal-string matching as the sole test. Semantic equivalence may be considered only where the criterion is explicit and the source meaning is demonstrably the same. Disclose any manual interpretation and guard against circular scoring.

## 4. Required campaign-level assessment

Return separate dispositions for:
1. Each of the four scenarios.
2. Each of the 12 assertions, with counts by status.
3. M3 for the same bounded four-path scope.
4. M4 for the same bounded four-path scope.

Do not claim system-wide M3/M4. Do not combine unrelated subcomponent successes to imply integrated maturity. Explain whether this second campaign is genuinely independent and comparable to the first. If the execution conditions do not support that conclusion, state the limitation rather than treating the campaign as an independent replay.

For M4, explicitly consider:
- comparability with the frozen first-campaign scenarios;
- independent end-to-end execution and repeatability;
- regression evidence relevant to the cross-interface scope (not merely a subcomponent);
- independent review of both campaigns;
- limits of private Actions log access;
- absence of platform-level runtime fingerprints, if still unavailable.

## 5. Required output

Produce a standalone campaign report containing:

1. Campaign identity, executor and independence provenance.
2. Repository branch/HEAD and source snapshot.
3. Materials retrieved, read fully/partially, or unavailable.
4. Scenario-by-scenario procedures, observations and outcomes.
5. Twelve-row assertion table.
6. M3 assessment.
7. M4 assessment.
8. Deviations from the first campaign and comparability analysis.
9. Limitations, unknowns and exact follow-up evidence needed.
10. Overall disposition and confidence.

Cite exact repository paths, blob SHAs, commit SHAs, run IDs and source sections wherever available. Separate observed facts, interpretation and unknowns. Include the report as a separate artifact returned to the user.

## 6. Strict prohibitions

- READ-ONLY: no commits, file edits, branch operations, PRs, merges, releases, deployments, settings changes or external-system actions.
- Do not access or rely on the original Dasha–ChatGPT conversation or unpublished executor reasoning.
- Do not assume the first campaign's conclusions are correct.
- Do not invent source contents, execution metadata, approvals, acknowledgements or missing CI evidence.
- Do not alter Learning State, competency levels, Architecture 2, Matrix, Implementation Map or Governance.
- Do not claim system-wide maturity or a platform-level integration mechanism.

## 7. Handoff

Return the completed report to the user. The report is evidence for subsequent Dasha Quality review; it does not automatically change the first campaign's accepted disposition or any maturity claim. The second campaign is not complete until its source provenance, limitations and report have been checked by Dasha Quality and independently reviewed under a separately recorded assignment.
