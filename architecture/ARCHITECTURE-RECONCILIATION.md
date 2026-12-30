# Dasha — Architecture Reconciliation

**Status:** Draft 1.2 — target model approved as the basis for transition on 21.12.2026; this document remains Draft and does not amend normative Architecture 2.  
**Purpose:** reconcile the current Architecture 2 model with the documented functions, ownership boundaries, and implementation evidence.  
**Repository snapshot reviewed:** `olegsh247-stack/Dasha`, `main` @ `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9` (live HEAD checked 30.12.2026).  
**Scope:** documentation and repository state visible at the stated commit. This is not an audit of the entire ChatGPT platform or any unexposed runtime.

## 1. Executive conclusion

**Decision status:** the user approved the target architecture model on 21.12.2026 as the basis for the next transition stage. This decision does not amend or replace current normative Architecture 2, close residual risk AR-07, or authorize technical implementation.

Architecture 2 provides a coherent high-level structure, but its current System list does not fully represent the documented operating functions. Several responsibilities are distributed across documents, some ownership boundaries are inconsistent, and the architecture does not consistently distinguish functional mechanisms from implementation components.

The approved transition target model retains the existing structural blocks and distinguishes five System mechanisms from four cross-cutting functions:

**System mechanisms**
- Knowledge
- Learning
- Evidence
- Governance
- Evaluation

**Cross-cutting functions**
- Quality
- Communication
- Error Management
- Continuity

**Implementation Layer** is a separate realization layer, not a peer System mechanism. This taxonomy is approved as the target model for transition; it is not yet an amendment to normative Architecture 2 and must not be represented as the current canonical architecture.

The repository contains a substantial documented operating model and selected automation for repository checks. The inspected `main` snapshot and current working-branch tree do not confirm executable implementations of a Knowledge Router, Knowledge Index, Evidence Engine, Evaluation Engine, or a general integration bus. Documentation and bounded simulations must not be represented as proof that these components run.

## 2. Method and source boundary

The review used the same-commit repository snapshot listed above and the canonical documents relevant to Architecture 2, including:

- `architecture/DASHA-V2-ARCHITECTURE.md`
- `professional-learning-system/core/knowledge-management.md`
- `professional-learning-system/core/governance.md`
- `professional-learning-system/core/quality.md`
- `professional-learning-system/core/communication.md`
- `professional-learning-system/core/error-management.md`
- `professional-learning-system/learning-system/SKILL.md`
- `learning/COMPETENCY-REGISTER.md`
- `continuity/CURRENT-STATE.md`
- `.github/workflows/quality.yml`
- `architecture/FUNCTIONAL-INTERFACE-MATRIX.md`
- [Historical correction plan snapshot](https://github.com/olegsh247-stack/Dasha/blob/c8ff9e21b64693e0e289ce7f4d51335f578dfa8c/architecture/ARCHITECTURE-DRAFT-CORRECTIONS-MAP.md) — reviewed historical source; the completed working-plan file is no longer maintained on current `main`.
- `architecture/IMPLEMENTATION-VERIFICATION-MAP.md`
- `quality/EVALUATION-PROTOCOL.md`
- `quality/baselines/2026-12-16-baseline-b/BASELINE-B-TEST-SET-v1.1.md`
- `quality/baselines/2026-12-16-baseline-b/SCORING-RUNS-1-3.md`

Repository inventory at the transition baseline: 159 files — 153 Markdown, 2 YAML workflow files, 2 JSON files, 1 JSONC file, and 1 `.gitkeep` file. The complete recursive Git tree for `architecture/interface-reconciliation` @ `8cd87bd1531f9d7c87045fd4fe873ad11a7175fb` was checked. No standalone application source files (for example, Python, JavaScript/TypeScript, or SQL modules) were present; the two YAML workflows contain selected GitHub Actions automation and inline commands.

The inventory and document review establish what is present in the repository. They do not prove the absence of platform-level capabilities outside the repository.

### 2.1. Changes since the previously reviewed snapshot

The previous reconciliation snapshot was `main` @ `c8ff9e21b64693e0e289ce7f4d51335f578dfa8c`; the intermediate review used `main` @ `ac7b9daea58ae42abeac5f6a232a4a22b5f6a017`. This document's current source check uses live `main` @ `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9` (30.12.2026). The following historical findings remain relevant; current branch-specific evidence is recorded separately in the Project State Audit and Implementation & Verification Map.

- `learning/GOVERNANCE-PRACTICAL-TESTS.md` was added as the consolidated V1–V8 evidence register. It records V5.1 and V5.2 as bounded synthetic learning checks, V6 as complete for the approved Protocol v1.1 and reviewer-accepted Baseline B scope, V7 as limited prior-session/cold-start evidence, and V8 as a simulation-based learning series rather than operational validation.
- `professional-learning-system/core/governance.md` was updated. Its current §6 requires a separate pre-action check for each atomic external or state-changing operation; branch creation, file write, commit, push, merge and other operations remain distinct. Its branch-cleanup rule is automatic and does not authorize manual deletion.
- `.github/workflows/quality.yml` changed, and the current main commit has a successful Repository quality run recorded in the Implementation & Verification Map. The result covers only the configured repository checks.
- Baseline B is completed and reviewer-accepted PASS under Evaluation Protocol v1.1, as recorded in the evaluation and learning evidence. However, the current normative `architecture/DASHA-V2-ARCHITECTURE.md` still contains the older “not conducted / not assigned” wording on both `main` and the current working branch. That source discrepancy is intentionally not corrected in this package because the user expressly prohibited changes to normative Architecture 2. The target functional model was separately approved as the basis for transition on 21.12.2026; that approval does not amend canonical Architecture 2.
- The old `architecture/ARCHITECTURE-DRAFT-CORRECTIONS-MAP.md` and `professional-learning-system/MODULE-REGISTRY.md` were removed from current `main`. The latter was a learning-module registry, not an external Project Registry; its former presence never established the Project Registry required by Architecture 2 §1.4.
- The current `README.md`, onboarding instructions, Learning Log, continuity index and manifest were also refreshed. Source references and status statements in this Draft set were checked against current `main`, not carried forward from the older review.

The 61-commit comparison is a repository diff, not proof that every platform-level capability changed or is visible. Claims about runtime behavior remain limited to the inspected repository and recorded test evidence.

## 3. Current Architecture 2 structure

Architecture 2 currently describes these principal blocks:

- Core / Identity
- System mechanisms, including Knowledge Router, Knowledge Index, Learning System, Governance and Evidence Management
- Professional Domains
- Project Registry
- Retrieval & Quality Control (the legacy grouping defined in Architecture 2, §1.5)

The current Architecture 2 source still contains Retrieval & Quality Control as a named grouping. This Reconciliation records that historical source state. The target model in this Draft excludes R&QC as a separate structural grouping or coordinating component; its responsibilities are assigned to existing functions below. This does not amend Architecture 2 itself.

The architecture also records a distinction between conceptual architecture and implementation status. Its implementation section explicitly warns that describing a component does not mean that it has been implemented or works.

The reconciliation preserves the existing Core / Identity, Professional Domains and Project Registry blocks. It does not collapse them into the System mechanism list.

## 4. Function-by-function reconciliation

### 4.1. Knowledge

**Current source:** `professional-learning-system/core/knowledge-management.md`.

Knowledge Management already covers source authority and ownership, information types, retrieval, provenance, Learning State, Evidence Level, attribution, migration, synchronization and integrity controls. It also contains the operational Retrieval procedure.

**Finding:** the document currently combines knowledge lifecycle and retrieval responsibilities with evidence-related concepts and normative E0–E5 definitions.

**Target:** Knowledge owns the lifecycle of knowledge and retrieval: discovery, selection, authority, classification, provenance, storage, indexing, retrieval, application, refresh and source-conflict handling. It does not own normative competency levels or final substantiation decisions for claims.

### 4.2. Learning

**Current sources:** `professional-learning-system/learning-system/SKILL.md`, `learning/LEARNING-SYSTEM.md`, and `learning/COMPETENCY-REGISTER.md`.

The repository contains learning methodology, learning records, competency registers and evidence requirements.

**Finding:** normative E0–E5 definitions are currently located in Knowledge Management, while Learning materials and the Competency Register rely on those definitions.

**Target:** Learning owns the competency model, learning objectives, competency criteria/rubrics, curricula, practice and normative E0–E5 definitions. For a competency decision, Learning receives two distinct inputs: **Evaluation** reports measured performance against Learning's approved competency criteria and the applicable standards supplied by Quality; **Evidence** reports whether the claims and supporting material are substantiated. Learning interprets both inputs within its competency model and alone makes and records the competency-level decision. Evaluation does not assign or promote a level; Evidence does not assign a level or measure performance; Quality defines standards and reviews process conformance but does not make the competency decision. Domain-specific registers continue to record actual levels and their supporting evidence. The approved transition model identifies Learning as the target owner for normative E0–E5 definitions. This transition stage does not transfer them: Knowledge Management remains the current normative source until a separate transfer decision and synchronized source updates.

### 4.3. Evidence

**Current sources:** Knowledge Management and Quality.

Evidence-related responsibilities are distributed across provenance, source relevance, evidence levels, attribution, uncertainty and audit requirements.

**Finding:** there is no single, clearly bounded generic Evidence function in the current architecture.

**Target:** Evidence assesses whether claims and their supporting material are substantiated: claim type and essential premises, source relevance and provenance, sufficiency, completeness, corroboration, counterevidence, contradictions, uncertainty, scope, limitations and revision triggers. It transfers bounded findings to Learning for competency decisions but does not measure performance, assign E0–E5, or decide a competency level. Where a specific evaluation depends on claims already assessed by Evidence, Evidence may also transfer bounded substantiation context to Evaluation under Matrix contract INT-16. That context preserves claim scope, source basis and limitations; it does not transfer the substantiation decision or a performance conclusion. Knowledge retains source and retrieval records. Quality retains quality standards, audit requirements and review methodology.

### 4.4. Governance

**Current source:** `professional-learning-system/core/governance.md`.

Governance already defines authority, permissions, prohibitions, external-change control, project boundaries and GitHub change rules.

**Finding:** the function is documented, but Architecture 2 should make its cross-cutting authority explicit.

**Target:** Governance applies to every mechanism and every external or state-changing operation. It does not determine factual truth or replace professional methods.

### 4.5. Evaluation

**Current sources:** Architecture 2, Baseline A materials and Quality.

Architecture 2 describes historical and planned baseline work. Baseline A was completed on 11.11.2026 with three evaluated reports and 478/480 (99.58%). Baseline B (BB-2026-12-16-v1.1) was completed across three runs and reviewer-accepted as PASS: 457/480 (95.21%) supplementary aggregate. Baseline C is planned and has not been conducted.

**Finding:** Evaluation is not separately represented as a System mechanism, despite existing evaluation activity and the need to measure actual results.

**Target:** Evaluation is a distinct logical System function responsible for test design, applying competency criteria supplied by Learning and applicable quality criteria supplied by Quality, measuring actual performance, and recording method, conditions, reproducibility, deviations and regression results. Where a specific evaluation depends on a claim assessed by Evidence, Evaluation receives bounded substantiation context under Matrix contract INT-16 so that claim scope, source basis and limitations remain visible. Evaluation does not re-perform Evidence's substantiation assessment or convert its status into a measured result. It transfers its own measured outcomes, methods, conditions and limitations to **Learning** for interpretation within the competency model, and reports deviations against applicable quality standards to **Quality** for process-conformance review. Evaluation does not define competency criteria, substantiate claims, or decide competency levels. Learning alone interprets Evaluation results together with Evidence's substantiation findings and records the competency-level decision. This does not require an independent software engine at the outset.

Baseline A remains a historical, limited evaluation. It does not establish full architectural implementation or current system-wide performance. Baseline C must not be marked complete before relevant implementation and verification.

### 4.6. Quality

**Current source:** `professional-learning-system/core/quality.md` and `.github/workflows/quality.yml`.

Quality defines standards, audit methodology and review requirements. Repository automation checks selected documentation and structural properties.

**Finding:** Quality and Evidence overlap in some documentation, but their questions differ.

**Target boundary:**
- Evidence: are the claim and its supporting material adequately substantiated?
- Quality: does the process/work meet the applicable quality standard, and was the audit/review method followed?
- Evaluation: how did actual performance compare with the approved criteria under the recorded conditions?
- Learning: what do the measured result and substantiation findings mean within the competency model, and what competency level is justified?

Quality may audit whether evidence collection, handling, review and substantiation procedures conform to applicable quality and audit standards, including requirements for method, traceability, completeness and review. This is a process-conformance audit: Quality does not re-perform Evidence's assessment of whether a particular claim is substantiated and does not issue or replace the claim-substantiation verdict. Evidence remains the owner of that verdict. The Evidence-Based Audit Standard remains in Quality because it defines audit methodology and process requirements, not the generic claim-substantiation model.

### 4.7. Communication

**Current source:** `professional-learning-system/core/communication.md`.

Communication is documented as an operating function but is not clearly represented in the Architecture 2 System list.

**Target:** make Communication an explicit cross-cutting function for information exchange, reporting, status, handoffs, limitations and uncertainty disclosure.

### 4.8. Error Management

**Current source:** `professional-learning-system/core/error-management.md`.

Error registration, causal analysis, correction and prevention are documented, but Error Management is not clearly represented in the Architecture 2 System list.

**Target:** make Error Management an explicit cross-cutting function. The owner of the affected mechanism remains responsible for normative corrections to that mechanism.

### 4.9. Continuity

**Current sources:** `continuity/CURRENT-STATE.md` and `plugin-skills/dasha-chat-continuity-and-role-identity.md`.

Continuity documentation establishes live source recovery, decision navigation and context-restoration rules.

**Finding:** Continuity is documented but is not explicit in the Architecture 2 System list.

**Target:** represent Continuity as a cross-cutting function for state navigation, context recovery, decision history and next-step preservation. CURRENT-STATE remains a navigation index, not a source of current facts.

### 4.10. Implementation

**Current source:** Architecture 2 and repository technical artifacts.

The repository includes GitHub Actions and structured documentation controls.

**Finding:** implementation is a realization dimension, not a peer functional mechanism. A function may be documented without being implemented, and an implemented component may not yet be integrated or verified.

**Target:** define an Implementation Layer that records how each function is realized through documentation, procedures, platform capabilities, automation, code and integrations.

## 5. Additional structural blocks

### Core / Identity

Retain as the stable identity and common-principles layer. It is not a System mechanism.

### Professional Domains

Retain as independent subject-matter areas with their own methods, sources, curricula and evidence. Domain content must not be indiscriminately moved into shared Core.

### Project Registry

Architecture 2 §1.4 requires a dedicated external-project register. The working branch now establishes `projects/PROJECT-REGISTRY.md` as its canonical location and Dasha Project as the registry owner. The document is a public-safe metadata index, not a copy of project materials. Its initial public entry records TKS with a verified repository link and `main` revision. Private-project identities and links are intentionally excluded from this public file; they remain unregistered here rather than being inferred or disclosed. The registry is branch-only until any later integration decision.

### Workflow — task-level coordination responsibility

Workflow is a coordination responsibility assigned to the designated owner of a particular task; it is not an additional System mechanism, a separate authority center, or a substitute for Communication, Continuity, or Governance. The workflow owner preserves task and subject identifiers, scope, source/version context, constraints, handoff sequence and status, consumer acknowledgements, unresolved deficiencies, STOP/return/reopen/close states, and final disposition. Each function validates its own output and retains professional judgment. Workflow cannot grant permissions, override a function owner, convert a proposal into an approved decision, or authorize an external/state-changing action; Governance §6 and Matrix INT-12 remain controlling.

### Retrieval & Quality Control — historical source grouping and target disposition

Architecture 2, §1.5, names **Retrieval & Quality Control (R&QC)** and lists five responsibilities: control of knowledge retrieval; a retrieval trace log; control questions; assessment of answer completeness and quality; and checking whether knowledge gaps are detected. This is the historical description in the current canonical Architecture 2; it is retained here for traceability and is not carried forward as a separate target component.

**Target decision (11.12.2026):** exclude R&QC as a separate structural grouping and coordinating component. Its responsibilities are assigned as follows:

- control of source discovery, retrieval, provenance and retrieval trace — **Knowledge**;
- assessment of claim substantiation, including relevance, sufficiency, corroboration, counterevidence, contradictions and uncertainty — **Evidence**;
- quality standards, process requirements and audit — **Quality**;
- control questions, test design, measurement of answer completeness and assessment of gap-detection effectiveness — **Evaluation**.

The end-to-end integrity of the task is maintained through **Workflow and the interface contracts**, not through another component: the original task and subject identifiers, source scope, limitations, handoff status and final claim/result alignment must remain traceable across the sequence. Workflow coordinates the sequence; each function validates its own output. This does not transfer Evidence, Quality or Evaluation responsibilities to Workflow.

The functions remain distinct: Evidence assesses whether claims are substantiated; Quality defines and audits standards; Evaluation measures results against criteria; Knowledge owns retrieval and source traceability. No additional R&QC layer is introduced.

**Canonical-source constraint:** Architecture 2, §1.5, remains unchanged and canonical until separately revised. This Draft records the target decision but does not itself amend Architecture 2, authorize implementation, or remove the historical source reference.

**Conditions before any later normative amendment to Architecture 2 (not blockers to editorial completion of this Draft set):** verify that all five responsibilities have explicit owners and that the Matrix handoffs preserve context, limitations and object identity. The Project Registry source and record owner are designated in this branch; INT-13/14 remain logical contracts until their operational use is verified. Missing, private or unverified project data remains unknown/unregistered.

The discrepancy identifiers below use the `REC-AR-*` namespace and are local to this Reconciliation. They must not be confused with the separate audit register's `AR-*` identifiers, including audit **AR-02** (R&QC architectural position), **AR-03** (Learning/Evaluation overlap), **AR-06** (Quality/Evidence boundary), and **AR-07** (residual handoff/Project Registry risk). The audit IDs retain their original meaning; this Draft's local identifiers are prefixed to prevent collisions.

## 6. Discrepancy register

| ID | Finding | Required resolution | Priority |
|---|---|---|---|
| REC-AR-01 | Architecture 2 function list does not fully match the documented operating functions | Target model approved as the basis for transition on 21.12.2026; normative Architecture 2 remains unchanged pending practical handoff verification and a separate amendment decision | High |
| REC-AR-02 | Normative E0–E5 definitions are located in Knowledge Management | Approved transition target: Learning is the intended future owner. No transfer is made in this stage; Knowledge Management remains the current normative source until a separate transfer decision and synchronized source updates. | High |
| REC-AR-03 | Evidence responsibilities are distributed | Represented in this target Draft: Evidence has a distinct claim-substantiation responsibility and interfaces INT-01, INT-02 and INT-15; it does not measure performance or decide competency levels. Canonical Architecture 2 remains unchanged. | High |
| REC-AR-04 | Evaluation is not a distinct System mechanism | Represented in this target Draft: Evaluation is a distinct logical System function that measures results against Learning criteria and Quality standards; no separate engine is assumed. Canonical Architecture 2 remains unchanged. | High |
| REC-AR-05 | Communication is documented but not explicit in the System list | Represented in this target Draft as a cross-cutting function for information exchange, reporting, status, handoffs, limitations and uncertainty disclosure. Canonical Architecture 2 remains unchanged. | Medium |
| REC-AR-06 | Error Management is documented but not explicit in the System list | Represented in this target Draft as a cross-cutting function; the owner of the affected mechanism remains responsible for its normative and technical correction. Canonical Architecture 2 remains unchanged. | Medium |
| REC-AR-07 | Continuity is documented but not explicit in the System list | Represented in this target Draft as a cross-cutting function for context recovery, decision continuity and next-step preservation; CURRENT-STATE remains a navigation index. Canonical Architecture 2 remains unchanged. | Medium |
| REC-AR-08 | Implementation appears at risk of being treated as a peer mechanism | Represented in this target Draft as a separate realization layer; functional owners retain authority over requirements and Implementation does not acquire independent policy authority. Canonical Architecture 2 remains unchanged. | High |
| REC-AR-09 | Quality and Evidence responsibilities overlap | Resolved in this target Draft: Evidence owns claim-substantiation judgments; Quality owns standards and audits process conformance (including evidence-handling methodology), without replacing the substantiation verdict; Evaluation measures results against criteria. This does not amend canonical Architecture 2. | High |
| REC-AR-10 | Dedicated external Project Registry source was not identified | Resolved in this branch: canonical path `projects/PROJECT-REGISTRY.md`; owner Dasha Project. Initial public record only; private project metadata is not disclosed or inferred. | Medium |
| REC-AR-11 | Retrieval & Quality Control overlaps several functional responsibilities | Resolved in the target Draft model: allocate the five source responsibilities to Knowledge, Evidence, Quality and Evaluation; preserve end-to-end handoff integrity through Workflow and interface contracts, without a separate grouping | Medium |

## 7. Approved target architecture for transition (21.12.2026; not yet normative Architecture 2)

### Structural layers

1. Core / Identity
2. Professional Domains
3. Project Registry
4. System mechanisms
5. Implementation Layer

### System mechanisms

- Knowledge
- Learning
- Evidence
- Governance
- Evaluation

### Cross-cutting functions

- Quality
- Communication
- Error Management
- Continuity

Quality remains a distinct function with its own standards and interfaces. Its cross-cutting application does not make it an authority over Evidence or Evaluation.

The exact placement of cross-cutting functions in a future Architecture 2 diagram is a presentation decision. The classification and responsibility boundaries are approved as the transition target; they do not amend the current canonical Architecture 2.

## 8. Required documentation alignment

| Document | Required change |
|---|---|
| `architecture/DASHA-V2-ARCHITECTURE.md` | Update System list; add Evaluation; represent cross-cutting functions; separate Implementation Layer; clarify component groupings |
| `professional-learning-system/core/knowledge-management.md` | Clarify Knowledge ownership; retain the current normative E0–E5 definitions, retrieval, provenance and source handling unless and until a separate architecture decision approves a transfer and synchronized source updates are completed |
| `professional-learning-system/learning-system/SKILL.md` | If a separate architecture decision approves transfer of normative E0–E5 ownership, update Learning as the normative source in the same coordinated change; until then, Learning remains a consumer of the current Knowledge Management definitions |
| `learning/COMPETENCY-REGISTER.md` | Preserve actual competency levels and evidence; refer to Learning for normative definitions |
| `professional-learning-system/core/quality.md` | Clarify boundary between audit standards, Evidence and Evaluation |
| `professional-learning-system/core/communication.md` | Define communication interfaces and cross-cutting role |
| `professional-learning-system/core/error-management.md` | Define ownership, handoff and closure evidence |
| `continuity/CURRENT-STATE.md` | Preserve its navigation-only role; align references if canonical paths change |
| Project Registry source | Canonical location and registry owner established in this branch; maintain only verified, publication-safe metadata and keep private/unverified records out of the public file |

## 9. Minimum handoff contracts

The detailed functional contracts are specified in [Functional Interface Matrix](FUNCTIONAL-INTERFACE-MATRIX.md). At minimum:

- Knowledge supplies claim context, sources, provenance and retrieval scope to Evidence.
- Evidence returns substantiation status, limitations and conflicts to Knowledge.
- Governance supplies permissions and constraints to all mechanisms.
- Quality supplies applicable quality standards and process criteria to Evaluation.
- Learning supplies competency models and competency criteria/rubrics to Evaluation.
- Evaluation supplies measured results, methods, conditions and limitations to Learning and quality deviations to Quality.
- Where a specific evaluation depends on a claim assessed by Evidence, Evidence supplies bounded substantiation context to Evaluation under INT-16; Evaluation retains independent measurement and does not replace the substantiation verdict.
- Evidence supplies claim-substantiation findings, counterevidence and limitations to Learning; it does not assign competency levels.
- Learning integrates Evaluation results and Evidence findings, then records the competency decision under its model.
- Error Management coordinates correction and prevention with the affected function.
- Communication makes status and limitations clear.
- Continuity preserves canonical references and verified work state.
- Workflow, through the designated task owner, coordinates the sequence and preserves task/subject identity, context, limitations, handoff status, acknowledgement and final disposition. It is not a separate mechanism or permission authority.
- Implementation reports actual realization and verification evidence without changing functional ownership.

These are logical contracts; they do not assert the existence of automated APIs or a message bus.

## 10. Limitations and unresolved decisions

1. The repository snapshot does not expose the complete ChatGPT platform runtime.
2. No independent executable Knowledge Router, Knowledge Index, Evidence Engine or Evaluation Engine was confirmed in the inspected repository tree.
3. GitHub Actions demonstrate selected repository automation, not system-wide behavioral evaluation.
4. Baseline A remains historical and limited; Baseline B is completed and reviewer-accepted (BB-2026-12-16-v1.1); Baseline C remains unperformed. The factual Baseline B correction has been applied to Architecture 2 on this working branch only. `main` remains unchanged. Separately, the user approved the target function model as the basis for transition on 21.12.2026; the current normative Architecture 2 has not been amended.
5. The Project Registry source and owner are established on this branch at `projects/PROJECT-REGISTRY.md` (Dasha Project). The initial public record is limited to verified, publication-safe metadata; private and otherwise unverified project records are intentionally not listed. Matrix INT-13/14 remain logical contracts, not automated integrations.
6. The exact implementation technology and deployment model remain outside this reconciliation.

## 11. Conclusion and next phase

The approved transition target model separates functional responsibility from structural organization and technical realization. Its target includes Learning as the intended future owner of E0–E5 (without transfer in this stage), a distinct Evidence function, explicit Evaluation, explicit cross-cutting functions, and a separate Implementation Layer. These target decisions do not by themselves amend the current normative Architecture 2.

The [Implementation & Verification Map](IMPLEMENTATION-VERIFICATION-MAP.md) assesses maturity and evidence against the approved transition target model. The Map does not establish implementation or authorize technical implementation.

**Architecture is a model of responsibilities and boundaries. A documented component is not a running component; a running component is not an integrated component; and integration is not proof of verified performance.**
