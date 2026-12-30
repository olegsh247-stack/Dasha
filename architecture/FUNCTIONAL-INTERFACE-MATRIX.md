# Dasha — Functional Interface Matrix

**Status:** Draft 1.2 — target model approved as the basis for transition on 21.12.2026; interface document remains Draft pending practical validation.  
**Purpose:** define functional ownership boundaries and minimum information contracts between Dasha's system mechanisms.  
**Canonical repository snapshot reviewed:** `olegsh247-stack/Dasha`, `main` @ `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9` (live HEAD checked 30.12.2026).  
**Authority:** this matrix is a design artifact for review; it does not supersede the canonical source documents or itself authorize implementation. The latest repository and evidence refresh is recorded in the Project State Audit dated 30.12.2026; the matrix's practical-validation status is unchanged by XFE task-performance results.

## 1. Architectural model

The user approved this target model on 21.12.2026 as the basis for transition. This Matrix does not supersede or amend current normative Architecture 2, does not close AR-07, and does not authorize implementation. Its lifecycle status remains Draft pending practical validation.

The approved transition target structure distinguishes:

1. **Core / Identity** — stable identity, operating principles, and common behavioral constraints.
2. **Professional Domains** — subject-matter knowledge, methods, standards, curricula, and domain-specific evidence.
3. **Project Registry** — identifies independent external projects and their boundaries; it is not a substitute for each project's own source of truth.
4. **System mechanisms** — five cross-domain mechanisms: Knowledge, Learning, Evidence, Governance, and Evaluation.
5. **Cross-cutting functions** — Quality, Communication, Error Management, and Continuity. They apply across mechanisms but are not classified as peer System mechanisms in the approved transition target.
6. **Implementation Layer** — describes how functions are realized through documentation, procedures, platform capabilities, automation, or software. It is a realization layer, not a functional mechanism.

## 2. Functional ownership matrix

| Function / layer | Classification | Primary responsibility | Owns | Does not own |
|---|---|---|---|---|
| Knowledge | System mechanism | Knowledge lifecycle and retrieval | Discovery, selection, source authority, classification, provenance, storage, indexing, retrieval, application, refresh, source conflicts | Normative competency levels; final evidential judgment for claims; permissions |
| Learning | System mechanism | Professional development and competency decisions | Learning objectives, curricula, learning sequence, practice, competency model and criteria/rubrics, target ownership of normative E0–E5 definitions (current canonical source remains Knowledge Management until a separate authorized transfer), interpretation of substantiated evidence, competency-level decisions and learning progress | Source authority for external project facts; independent measurement of performance; generic claim-substantiation assessment |
| Evidence | System mechanism | Substantiation of claims and supporting evidence | Claim types and essential premises; source relevance, provenance, sufficiency, completeness, corroboration, counterevidence, contradictions, uncertainty, substantiation status, scope and limitations; review findings for Learning | General knowledge storage; performance measurement or test execution; competency-level decisions; quality policy; permission decisions |
| Governance | System mechanism | Authority and change control | Permissions, prohibitions, risk boundaries, approvals, action scope, external-change control, project boundaries | Professional methods or factual truth of claims |
| Evaluation | System mechanism | Measurement of actual performance and results | Test design, application of approved competency and quality criteria, behavioral/performance assessment, reproducibility, regression assessment, methods, conditions and evaluation records | Defining competency models or criteria; deciding competency levels; substantiating claims; defining general quality policy; maintaining learning curricula |
| Quality | Cross-cutting function | Standards and quality requirements | Quality principles, quality acceptance standards, audit methodology, review requirements, quality thresholds, review of whether evaluation/audit processes follow applicable standards; audit of evidence-handling and substantiation procedures for conformance with applicable standards | Generic claim-substantiation decisions or verdicts on whether a particular claim is substantiated; competency-level decisions; execution of every evaluation |
| Communication | Cross-cutting function | Information exchange and reporting | User-facing communication, status reporting, handoff clarity, uncertainty disclosure, report structure | Authority to change underlying facts or decisions |
| Error Management | Cross-cutting function | Error lifecycle and prevention | Error registration, severity, causal analysis, correction, prevention, recurrence tracking, closure evidence | Unilateral permission to change protected systems |
| Continuity | Cross-cutting function | Preservation and recovery of work state | Context recovery, decision continuity, current-state navigation, next-step preservation, project-session handoff | Source of truth for current external facts; replacement for live verification |
| Implementation Layer | Realization layer | Technical and operational realization | Mapping functions to documents, procedures, platform features, automation, code, integrations, tests and runtime components | Independent policy authority or ownership of the functional requirements |

## 2.1. Terminology: Evidence, Evidence Level, and Evidence Management

The following terms refer to different architectural concepts and must not be used interchangeably:

- **Evidence** — the functional responsibility for assessing whether a claim is substantiated by its supporting material. This includes examining source relevance and provenance, sufficiency, completeness, corroboration, counterevidence, contradictions, uncertainty, scope, and limitations. Evidence does not assign competency levels.
- **Evidence Level (E0–E5)** — the scale used to describe how convincingly a specific competency is substantiated. Its current normative definitions and operating rules remain in `professional-learning-system/core/knowledge-management.md`, Section 5. The approved transition target identifies Learning as the intended future owner; this transition stage does not transfer the normative source or change the current canonical document.
- **Evidence Management** — the name of a mechanism listed in the current canonical Architecture 2 specification, Section 1.2. That architectural label is not, by itself, a definition of the target Evidence function in this Matrix, nor evidence that a separately implemented component exists.

Use the full term when context could make the distinction unclear. A reference to Evidence must not silently mean the E0–E5 scale or the Evidence Management mechanism.

## 2.2. Workflow and task coordination

**Workflow is a task-level coordination responsibility, not a sixth System mechanism or an additional cross-cutting authority function.** It is assigned to the designated owner of the specific task or workflow; there is no separate global Workflow owner implied by this Matrix.

The task/workflow owner coordinates the agreed sequence and preserves:
- the original task, subject, claim and project identifiers, without silently replacing or broadening them;
- task scope, intended outcome, source boundaries, relevant source versions and retrieval context;
- applicable constraints, decisions, approvals and unresolved questions, with status and provenance;
- the responsible producer, accountable function owner and intended consumer at each handoff;
- transfer status, consumer acknowledgement, accepted output or a specific deficiency/conflict notice;
- STOP, blocked, return-for-clarification, reassessment, reopen and closure states, including reason and next responsible owner;
- final reconciliation between the original task, outputs received and disposition communicated to the requester.

Each function validates its own output and retains its professional and normative responsibility. Workflow coordinates sequence and traceability; it does not decide whether claims are substantiated, measure performance, assign competency levels, define quality standards, change source authority, or authorize actions. Communication owns faithful reporting; Continuity owns recovery/navigation of state; Error Management owns its error lifecycle; Governance retains permission and change-control authority. Before any external or state-changing operation, the task owner must use Governance §6 and INT-12 for that specific atomic action.

### Minimum operational records for task execution

The requirements above are instantiated through two linked records. They may be kept together in one task file or record set; they are not new mechanisms, approvals, or technical components.

**A. Task / Handoff Record — one per task or coordinated workflow**

- Stable Task ID; original request and unchanged subject/project identifiers.
- Task owner and accountable function owner; producer and intended consumer for each handoff.
- Scope, expected outcome, exclusions, source boundaries, exact refs/versions and retrieval context.
- Applicable constraints, decisions, approvals and unresolved questions, each with provenance and status.
- Ordered work steps and handoff records: producer, consumer, transfer time, output/evidence reference and transfer status.
- Consumer acknowledgement: accepted for the stated purpose, or a specific deficiency/conflict notice. Pending acknowledgement remains pending; silence is not acceptance.
- STOP, blocked, clarification, reassessment, reopen and closure dispositions, including reason, next owner and next action.
- Final reconciliation against the original request and a user-facing disposition.

**B. Action Authorization Record — one per atomic external or state-changing action**

- Stable authorization/request ID linked to the Task ID.
- Exact operation, target object, repository/system, branch/ref, file/resource and environment.
- Requesting actor/action owner; exact authority source and user instruction or standing decision, with date and scope.
- Intended effect, limits, exclusions, side effects (including CI, notifications, integrations and publication), dependencies and risk.
- Reversibility and recovery/rollback method.
- Applicable Governance source/version and explicit **ALLOW** or **STOP**, with rationale, conditions and expiry/recheck trigger.
- Execution disposition (performed, blocked, or not attempted), exact result/ref and separate post-action readback/verification evidence.

**Separation rules:** a Task/Handoff Record coordinates work and records receipt; it does not grant permission. An Action Authorization Record grants only the exact atomic action within its stated limits; it does not prove execution or task completion. A commit, branch-ref update, CI-triggering push, merge, publication and deployment are distinct operations and must not be collapsed into one implicit approval. Where a required field is unavailable, mark it unknown/not verified or pending with a reason; do not infer it.

## 2.3. Minimum persistent Claim / Evidence records

INT-01, INT-02, INT-15 and INT-16 use a small set of linked logical records. These define the minimum information that must persist; they do not prescribe a database, separate Evidence service, API, file layout or automated workflow. Records remain in the source-of-truth location owned by the responsible function. Other functions retain references and their own dispositions rather than copying or taking ownership of underlying records.

### A. Claim Record — owned by the function that originates and maintains the claim

- Stable **Claim ID** and claim revision; exact proposition wording.
- Claim classification where material: Fact, Conclusion, Hypothesis, Assumption or Unknown.
- Scope, context, relevant time period, intended use and material exclusions.
- Originating task/project and related competency or evaluation identifiers where applicable.
- Claim owner / originating function, creation or revision date, and provenance.
- Links to relevant source package(s), without replacing source materials or Knowledge's source-of-truth records.
- Current disposition/status and links to prior revisions or superseding claims where applicable.

A Claim ID identifies one proposition. A wording or scope correction that preserves the proposition creates a new revision and preserves the prior revision. A materially different proposition receives a distinct Claim ID. Every assessment identifies the exact Claim ID and revision assessed.

### B. Source Package — prepared and maintained by Knowledge

- Stable package/reference ID linked to the Claim ID and revision.
- Exact source identifiers, canonical locations, versions or immutable refs, publication/effective dates where available, and retrieval timestamps.
- Relevant excerpts or precise locations within each source, plus selection rationale or retrieval scope where material.
- Provenance, author/publisher and source type where available.
- Known limitations, missing materials, stale or inaccessible references, conflicts and counterevidence already identified.
- Clear separation of source content from Knowledge's interpretation or summary.

The package points to sources; it does not silently replace, rewrite or duplicate their canonical content. Unavailable metadata is marked unknown/not verified with a reason.

### C. Assessment Record — owned by Evidence

- Stable **Assessment ID**, linked to one exact Claim ID/revision and the Source Package version reviewed.
- Assessment date, responsible assessor/function, method and criteria/version, and review status where applicable.
- Exact assessment scope and intended decision/use.
- Sources and artifacts actually considered, with versions/refs.
- Findings on relevance, provenance, sufficiency, completeness, corroboration, counterevidence, contradictions and uncertainty.
- Substantiation status: `SUPPORTED`, `PARTIALLY_SUPPORTED`, `UNSUPPORTED`, `DISPUTED` or `INCONCLUSIVE`.
- Conclusion boundaries, exclusions, limitations, unresolved questions and reassessment triggers.
- Links to prior or superseding assessments; a new assessment does not erase the earlier result.

Status meanings:
- `SUPPORTED` — reviewed material adequately supports the exact claim within the stated scope.
- `PARTIALLY_SUPPORTED` — only an identified part of the claim or scope is supported; state which part and what is not.
- `UNSUPPORTED` — reviewed material does not adequately support the claim; this is not, by itself, proof that the claim is false.
- `DISPUTED` — material sources or assessments conflict and the conflict remains unresolved.
- `INCONCLUSIVE` — available evidence is insufficient to reach a substantiation conclusion.

A status is not a competency level, measured performance result, legal determination or permission decision. Evidence reports substantiation; Learning decides competency levels; Evaluation measures performance; Governance controls authority; Quality defines and audits applicable standards.

### D. Recipient Disposition — owned by the receiving function

For each relevant handoff, retain a disposition linked to the Claim ID/revision, Assessment ID, interface contract and originating task where applicable:

- Receiving function / accountable recipient and transfer/acknowledgement date.
- Stated purpose for which the package is accepted or considered.
- Disposition: `ACCEPTED_FOR_PURPOSE`, `RETURNED_FOR_CLARIFICATION`, `EXCLUDED_WITH_REASON` or `PENDING`.
- Any deficiency, conflict, limitation or reason for exclusion.
- Follow-up owner and next action, if any.

Recipient acceptance confirms receipt and suitability for the stated purpose only. It does not alter the Evidence verdict, certify the underlying claim as universally true, assign a competency level, validate a performance result or authorize an external action.

### Linkage and preservation rules

- One Claim may have multiple source packages and multiple assessments. Every assessment is bound to one exact claim revision and the exact source package/version it reviewed.
- INT-01 transfers the Claim Record reference and Source Package from Knowledge to Evidence; it does not transfer the substantiation decision.
- INT-02 transfers the Assessment Record reference and findings from Evidence to Knowledge; Knowledge records its retrieval/record disposition without rewriting the Evidence assessment.
- INT-15 transfers the traceable substantiation result to Learning; Learning records its own disposition and makes any competency decision independently.
- INT-16 transfers a bounded assessment context to Evaluation; Evaluation records whether it is accepted for the stated evaluation context and measures performance separately.
- A material change to the claim, scope, source package or assessment method requires a new revision or Assessment ID as appropriate. Preserve prior records and their dates; do not overwrite history.
- A missing source, unavailable field, unresolved conflict or unassessed premise remains explicit. Do not infer support from silence, absence of counterevidence or recipient acceptance.

This is the minimum logical record contract. Implementation format, storage technology, automation and service boundaries remain separate decisions under the Implementation Layer and are not authorized by this section.

## 3. Structural blocks and boundaries

| Structural block | Role | Boundary |
|---|---|---|
| Core / Identity | Stable identity and common operating principles | Does not absorb professional-domain methods |
| Professional Domains | Domain-specific knowledge and practice | Each domain retains its own canonical sources and standards |
| Project Registry | Navigation and boundary metadata for independent projects | Does not copy or replace project repositories |
| System mechanisms | Cross-domain functional responsibilities | Each mechanism has a defined owner and interface |
| Implementation Layer | Realization and maturity of functions | Documentation alone is not implementation |

## 4. Minimum interface contracts

Interfaces describe logical information handoffs between functions. They do not imply that a software API, automated message bus, executable workflow, or runtime integration currently exists. The contracts below define functional expectations only; any technical realization must be assessed separately under Sections 7 and 9.

### Contract format and common rules

Each contract identifies its accountable owner, producer, consumer, purpose, transfer trigger, required input, expected output, validation, exception handling, and completion evidence.

- **Owner** is the single function accountable for the outgoing handoff in the stated direction. For a multi-stage exchange, each stage has its own owner, producer, and consumer; accountability must not be shared ambiguously.
- **Producer** prepares and transfers the information. **Consumer** receives it and validates it for the stated purpose.
- Each transferred output uses the following minimum logical record structure (fields may be marked not applicable only with a reason): contract ID and direction/stage; record ID; subject/claim/task identifier; producer and accountable owner; intended consumer; creation/transfer date and relevant source/version references; status; substantive content/result; unknown or unavailable fields; conflicts and their sources/scope; limitations and assumptions; validation result; consumer acknowledgement and disposition; follow-up owner and next action where applicable. This is a logical content requirement, not a prescribed API, JSON schema, database, or technical integration.
- A transfer is complete only when the consumer has acknowledged receipt and either accepted the information as complete for the stated purpose or returned a specific deficiency/conflict notice. Acknowledgement is a logical completion condition, not a claim that a technical acknowledgement mechanism exists.
- Required information that is unavailable must be marked explicitly as unknown, unavailable, or not verified; it must not be silently inferred.
- Conflicts are preserved with their source and scope. No contract authorizes one function to take over another function's normative responsibility.
- Where the contract refers to an external action, approval, or change, the applicable Governance rules remain controlling. The action-specific pre-action control is defined in INT-12; this general rule notice does not replace that contract.

### INT-01 — Knowledge → Evidence: claim context and source package

**Owner:** Knowledge  
**Producer:** Knowledge  
**Consumer:** Evidence  
**Purpose and scope:** provide the material needed for Evidence to assess whether a specified claim is substantiated. Knowledge supplies retrieval context and source traceability; it does not decide evidential sufficiency.

**Transfer trigger:** a claim is submitted for substantiation, or an existing claim requires reassessment because its source set, scope, or retrieval context has materially changed.

**Required input:**
- stable claim identifier and exact claim wording;
- claim scope, context, relevant time period, and intended use;
- source references sufficient to locate the underlying materials;
- source identity, version/date, retrieval timestamp, and relevant provenance;
- retrieval query/scope or selection rationale where material;
- relevant excerpts or locations within sources;
- known source limitations, missing material, and unresolved source conflicts;
- distinction between directly observed source content and Knowledge's interpretation or summary.

**Expected output:** the Claim Record reference and a versioned Source Package as defined in §2.3, in which each source can be located and its relevance to the claim understood. The package must preserve source boundaries and explicitly identify gaps; it does not include an Evidence verdict.

**Validation:** Evidence checks that the claim is unambiguous; source references resolve; provenance and dates are present where available; source excerpts support the described context; limitations and known conflicts are disclosed; and the package does not present interpretation as source fact.

**Error / incomplete / conflict handling:** return a deficiency notice identifying missing claim context, inaccessible or stale references, provenance gaps, or conflicting source versions. Knowledge corrects the package or records why the information cannot be supplied. Evidence must not fill material gaps by silently inventing or assuming source content.

**Completion evidence:** accepted claim-and-source package, with claim ID, source references/versions, transfer date, consumer acceptance or a recorded deficiency response.

### INT-02 — Evidence → Knowledge: substantiation findings and retrieval feedback

**Owner:** Evidence  
**Producer:** Evidence  
**Consumer:** Knowledge  
**Purpose and scope:** return substantiation findings that can improve knowledge records, source selection, and future retrieval. Evidence communicates its assessment; Knowledge remains responsible for knowledge records and retrieval.

**Transfer trigger:** Evidence completes or materially revises an assessment, identifies a source conflict or insufficiency, or determines that a source/retrieval limitation should affect future use.

**Required input:**
- claim identifier and assessed claim wording/scope;
- assessment status and date;
- source identifiers and versions reviewed;
- findings on relevance, sufficiency, corroboration, contradiction, and uncertainty;
- rejected or downgraded sources and the reasons;
- unresolved limitations and the exact scope of the conclusion;
- review or refresh trigger, if one is identified.

**Expected output:** the Assessment Record reference and findings defined in §2.3, linked to the exact claim revision and source package/version reviewed. It must not rewrite source records or silently change the factual content stored by Knowledge.

**Validation:** Knowledge checks that feedback is linked to resolvable claim/source identifiers, identifies the assessment scope and date, distinguishes findings from assumptions, and gives actionable reasons for source or retrieval changes.

**Error / incomplete / conflict handling:** return feedback with missing identifiers or unclear scope for clarification. If Evidence's finding conflicts with source metadata or another assessment, preserve both records and route the discrepancy for review; Knowledge does not overrule the substantiation judgment merely because it owns retrieval.

**Completion evidence:** feedback linked to the claim/source records, plus a recorded Knowledge disposition: applied to retrieval/records, deferred with reason, or disputed and escalated.

### INT-03 — Knowledge ↔ Learning: learning content and knowledge feedback

**Owner:** Knowledge for Knowledge → Learning; Learning for Learning → Knowledge.  
**Producer / Consumer:** specified separately for each direction below.  
**Purpose and scope:** keep learning materials grounded in traceable and current knowledge while returning learning-derived gaps and update needs to Knowledge. Learning retains ownership of curricula, competency models, and learning decisions.

**Transfer triggers:**  
- Knowledge → Learning: a learning unit is created or reviewed, a relevant source changes, or a material knowledge limitation is identified.  
- Learning → Knowledge: practice, assessment, or curriculum review identifies a knowledge gap, ambiguity, outdated reference, or recurring retrieval failure.

**Direction A — Knowledge → Learning**

**Required input:** learning-unit/topic identifier where available; current source references and versions; provenance and relevant dates; approved domain scope; material changes since the prior transfer; known uncertainty, limitations, and unresolved conflicts.

**Expected output:** a source-grounded learning content package or update notice, with traceable references and explicit caveats. Knowledge does not prescribe curriculum sequence or competency level.

**Validation:** Learning checks source relevance to the learning objective, currency for the intended use, traceability, completeness of material caveats, and consistency with the domain's authoritative sources.

**Direction B — Learning → Knowledge**

**Required input:** learning-unit or competency-area identifier; observed knowledge gap or ambiguity; practice/assessment context; relevant learner or cohort scope where appropriate; references to the material that exposed the gap; distinction between an individual learning need and a general source/content defect.

**Expected output:** a classified knowledge feedback item: missing topic, unclear explanation, stale reference, source conflict, retrieval failure, or domain-content issue. Learning does not directly alter Knowledge's source-of-truth records.

**Validation:** Knowledge checks that the feedback is specific, traceable to a learning context, and distinguishes an information-source defect from a curriculum or teaching-method issue.

**Error / incomplete / conflict handling:** return incomplete feedback for clarification. If Learning's pedagogical interpretation differs from the source content, preserve the distinction and resolve the source question through Knowledge's source-authority process; do not silently rewrite either record.

**Completion evidence:** for each direction, a traceable content/update package or feedback item, with source or learning-unit identifiers, date, and recipient acceptance/disposition.

### INT-04 — Governance → All mechanisms and cross-cutting functions: authority constraints

**Owner:** Governance  
**Producer:** Governance  
**Consumer:** each System mechanism and cross-cutting function receiving or acting on a relevant Governance rule or decision  
**Purpose and scope:** make applicable permissions, prohibitions, constraints, approval status, and action boundaries available to functions. This general interface does not replace the action-specific Workflow → Governance → Workflow pre-action ALLOW/STOP contract in INT-12.

**Transfer trigger:** a rule or decision is created, changed, withdrawn, expires, or becomes applicable to a function, project, action, or risk context; or a function requests clarification of an existing constraint.

**Required input:**
- rule/decision identifier and authoritative source;
- status, effective date, and review/expiry condition where applicable;
- applicable actor, function, project, system, environment, and action scope;
- permissions, prohibitions, conditions, and required approvals;
- limits, exceptions, escalation route, and consequence of missing authorization;
- version or change reference.

**Expected output:** a traceable statement of applicable authority and constraints, including an explicit indication when permission is not established. A general rule notice is not itself an action-specific approval unless it expressly says so and meets the applicable Governance requirements.

**Validation:** the receiving function checks authority source, status, effective scope, currency, applicability, and whether required approvals are actually present. Ambiguity is treated as unresolved, not as permission.

**Error / incomplete / conflict handling:** stop only the action or process step that depends on the unresolved authority; seek clarification from Governance or the designated authority. Preserve conflicting rule versions and escalate according to Governance. No receiving function may broaden, waive, or reinterpret a prohibition to create permission.

**Completion evidence:** identified rule/decision version and recipient acknowledgement or a recorded applicability question/escalation. For a particular state-changing action, retain the separate action-specific authorization evidence required by Governance.

### INT-05 — Quality → Evaluation: standards and evaluation criteria

**Owner:** Quality  
**Producer:** Quality  
**Consumer:** Evaluation  
**Purpose and scope:** provide the standards and acceptance requirements against which Evaluation measures actual results. Quality defines the requirements; Evaluation applies them.

**Transfer trigger:** an evaluation is planned or revised, applicable standards change, or a review identifies missing or ambiguous evaluation criteria.

**Required input:**
- evaluation subject and intended scope;
- applicable quality standard, version, and authority;
- criteria, thresholds, tolerances, and acceptance conditions;
- required test/review method and minimum coverage;
- severity or classification rules for deviations;
- exclusions, assumptions, and known limitations;
- review or approval status of the criteria.

**Expected output:** a versioned evaluation-criteria package that is sufficiently precise to be applied consistently and that distinguishes mandatory criteria from guidance.

**Validation:** Evaluation checks that each criterion is observable or otherwise assessable, has a defined scope and interpretation, is traceable to an applicable standard, and does not contain contradictory thresholds or undefined acceptance terms.

**Error / incomplete / conflict handling:** return ambiguous or conflicting criteria to Quality for clarification. Evaluation must not invent thresholds or silently lower acceptance requirements. If criteria cannot be made operational, record the limitation and do not claim a conclusive evaluation against them.

**Completion evidence:** accepted criteria package with standard/version references, scope, and Evaluation acknowledgement or recorded clarification request.

### INT-06 — Evaluation → Quality: results and quality deviations

**Owner:** Evaluation  
**Producer:** Evaluation  
**Consumer:** Quality  
**Purpose and scope:** provide measured results and deviations so Quality can review compliance with standards and identify systemic quality issues. Evaluation reports results; Quality owns quality policy and review methodology.

**Transfer trigger:** an evaluation or test cycle is completed, a material deviation is found, or a regression/recurrence changes the previously reported result.

**Required input:**
- evaluation/test identifier, subject, scope, and date;
- criteria and standard versions applied;
- method, conditions, environment, and relevant configuration;
- observed results and supporting records;
- deviations, failures, severity, and affected scope;
- repeatability/reproduction information where available;
- exclusions, uncertainty, and untested areas;
- evaluator identity/role and review status.

**Expected output:** a reproducible evaluation result package, including pass/fail/partial/inconclusive outcome as appropriate, deviations against each applicable criterion, and explicit limits on the conclusion.

**Validation:** Quality checks traceability to the criteria, sufficiency of test coverage for the stated scope, reproducibility of reported results, correct deviation classification, and separation of observations from interpretation.

**Error / incomplete / conflict handling:** return results with missing methods, criteria, or evidence for completion. If a result is disputed or not reproducible, retain the original result and record the challenge/retest; do not silently overwrite it. Quality may require review or further testing under its standards but does not fabricate Evaluation results.

**Completion evidence:** evaluation report/record with test ID, criteria version, result artifacts, deviations, and Quality review disposition.

### INT-07 — Evaluation → Learning: measured performance and learning feedback

**Owner:** Evaluation  
**Producer:** Evaluation  
**Consumer:** Learning  
**Purpose and scope:** transfer measured performance and assessment outcomes to Learning for interpretation against its competency model and criteria. Evaluation reports what was measured, how, under which conditions, and with what limitations. Learning retains authority to interpret the result and decide whether it changes a competency level.

**Transfer trigger:** an assessment or relevant evaluation is completed, repeated performance reveals a pattern, or reassessment identifies a material change.

**Required input:**
- learner/competency or learning-objective identifier, using appropriate data minimization;
- assessment purpose, scope, date, and conditions;
- competency criteria/rubric and version supplied or approved by Learning, plus any applicable Quality standard/version;
- test design, method, environment, configuration and evaluator;
- observed performance, raw/derived results and supporting artifact references;
- demonstrated strengths, gaps, error patterns and repeatability information;
- uncertainty, exclusions, accommodations or contextual factors relevant to interpretation;
- Evidence assessment reference and status, if performed; otherwise an explicit status such as not assessed, pending, or not applicable;
- evaluator and review status.

**Expected output:** a traceable measured-result package with outcome, applied criteria, method, conditions, supporting artifacts, deviations and limitations. The package may recommend practice or reassessment, but it does not assign or promote a competency level. An Evaluation result alone does not establish that its supporting claims are adequately substantiated.

**Validation:** Learning checks that the assessment aligns with its competency model and criteria, that the method and result artifacts are traceable, that relevant Evidence findings or their explicit absence are visible, and that contextual limitations are considered before making a competency decision.

**Error / incomplete / conflict handling:** return feedback with unclear criteria, missing result artifacts, insufficient scope or undisclosed limitations for clarification or reassessment. Preserve contradictory assessment results and evaluate whether they reflect different conditions, measurement limits or actual change. Do not treat an unassessed or pending Evidence status as positive substantiation. No automatic competency promotion follows from a single result.

**Completion evidence:** accepted feedback item with assessment, criteria and artifact references, Evidence assessment reference/status (or explicit absence), plus a Learning disposition such as incorporated into a learning plan, queued for review, competency decision recorded, or disputed with reason.

### INT-08 — Error Management ↔ All mechanisms and cross-cutting functions: error lifecycle

**Direction A — Reporting function → Error Management (error intake)**

**Owner:** the reporting function's designated reporter/owner  
**Producer:** reporting function  
**Consumer:** Error Management  
**Purpose and scope:** submit a traceable error, suspected error, near miss, recurring failure, or material inconsistency for registration and triage.

**Transfer trigger:** an error or material inconsistency is detected.

**Required input:** unique error/incident identifier if already assigned; reporter and date; affected function/project; observed and expected behavior/source; reproduction steps or available trace; impact, scope, severity estimate and confidence; immediate containment and its authorization basis, if any; suspected cause clearly distinguished from confirmed cause; related incidents.

**Expected output:** an error-intake record containing the reported facts, evidence references, uncertainty, and requested/known urgency. Error Management assigns the registry identifier if none exists.

**Validation:** Error Management checks actionability, evidence traceability, impact description, and whether uncertainty is explicit.

**Error / incomplete / conflict handling:** return a specific deficiency request; retain competing reports and source references where accounts conflict. Do not silently convert a suspected cause into a confirmed cause.

**Completion evidence:** intake record with identifier, transfer date, reporter, evidence references, and Error Management acknowledgement or deficiency notice.

**Direction B — Error Management → Affected function (investigation and correction assignment)**

**Owner:** Error Management  
**Producer:** Error Management  
**Consumer:** designated owner of the affected function  
**Purpose and scope:** coordinate triage and request investigation, correction, and prevention from the function that owns the affected behavior. Error Management coordinates; it does not take over the affected function's normative or technical ownership.

**Transfer trigger:** intake is accepted for triage and an affected function/owner is identified.

**Required input:** registered incident record; observed discrepancy and impact; available evidence; triage/severity status and rationale; assigned function owner; requested investigation/correction/prevention response; verification and closure requirements; authority constraints.

**Expected output:** an assigned-action record stating the accountable function owner, requested deliverables, priority rationale, due/review point if established, and unresolved questions.

**Validation:** the receiving function confirms scope, ownership, feasibility, and whether the request requires authority not yet established.

**Error / incomplete / conflict handling:** escalate disputed ownership or severity without assigning responsibility by assumption. Any protected/external correction remains subject to Governance authorization.

**Completion evidence:** acknowledged assignment or recorded ownership/authority dispute with escalation route.

**Direction C — Affected function → Error Management (investigation and correction response)**

**Owner:** designated owner of the affected function  
**Producer:** affected function  
**Consumer:** Error Management  
**Purpose and scope:** return the function's investigation, root-cause status, corrective/preventive action, and supporting evidence.

**Transfer trigger:** investigation or an assigned corrective/preventive action reaches a reportable state, including a finding that the cause remains unknown.

**Required input:** incident identifier; investigation scope and method; confirmed facts and unresolved hypotheses; root-cause status; correction/prevention performed or proposed; exact artifacts/versions; authorization evidence where required; verification evidence and limitations.

**Expected output:** a structured investigation/correction response that distinguishes completed, proposed, blocked, and not-applicable actions and links each status to evidence.

**Validation:** Error Management checks completeness, traceability, status accuracy, and closure criteria; the affected function remains responsible for technical/professional correctness.

**Error / incomplete / conflict handling:** return unsupported completion claims for evidence or status downgrade. Preserve uncertainty and dissent; do not close an incident solely because a fix was proposed.

**Completion evidence:** accepted response or recorded deficiency notice, with linked artifacts, authorization basis where relevant, and verification result/status.

**Direction D — Error Management → Reporter / designated closure reviewer (closure disposition)**

**Owner:** Error Management  
**Producer:** Error Management  
**Consumer:** reporter and designated closure reviewer/stakeholder  
**Purpose and scope:** communicate the incident's current disposition and whether closure criteria have been met, without replacing the affected function's responsibility for its correction.

**Transfer trigger:** closure review is completed, a material status changes, or closure is rejected/reopened.

**Required input:** incident and assignment identifiers; affected function's response; root-cause status; corrective/preventive actions; verification results; outstanding risks and limitations; closure criteria and reviewer disposition.

**Expected output:** a closure/disposition record stating open, blocked, closed, or reopened status, the rationale, residual risks, and any follow-up owner/action.

**Validation:** recipient checks that the disposition matches the evidence and that unresolved items are not represented as closed.

**Error / incomplete / conflict handling:** return unsupported closure rationale; preserve a disputed closure and escalate to the designated reviewer. Reopen when later evidence invalidates the closure basis.

**Completion evidence:** dated disposition record and recipient acknowledgement or recorded challenge/escalation.

### INT-09 — Communication ↔ All mechanisms and cross-cutting functions: status and handoff

**Direction A — Originating function → Communication (content submission)**

**Owner:** originating function's designated content owner  
**Producer:** originating function  
**Consumer:** Communication  
**Purpose and scope:** submit factual content and its authority/context for preparation as an internal or user-facing communication. The originating function remains accountable for the underlying facts and decisions.

**Transfer trigger:** a material status, result, decision, uncertainty, limitation, or next step must be communicated.

**Required input:** originating function and accountable content owner; subject and intended audience; purpose; current status/date/version; facts, results, decisions, and source references; interpretations/recommendations clearly labeled; uncertainty, limitations, assumptions, and unresolved questions; actions taken/not taken; confidentiality and disclosure constraints.

**Expected output:** a source-linked content package with approved factual scope, explicit status, known caveats, and any required review/approval status. It is not yet a sent communication.

**Validation:** Communication checks that the intended audience, purpose, source references, status, disclosure limits, and required content are sufficiently clear to prepare a faithful message. The originator remains responsible for factual accuracy.

**Error / incomplete / conflict handling:** return ambiguous or unsupported statements to the originating owner. Preserve disagreement between sources/functions rather than selecting a preferred account without authority.

**Completion evidence:** accepted content package or a specific deficiency/conflict notice, with originator and Communication acknowledgement.

**Direction B — Communication → Intended recipient (communication delivery)**

**Owner:** Communication for faithful presentation and completeness of the delivery; the originating function retains ownership of underlying facts/decisions.  
**Producer:** Communication  
**Consumer:** intended receiving function or user  
**Purpose and scope:** deliver an audience-appropriate communication or handoff without changing facts, decision status, uncertainty, or authority.

**Transfer trigger:** the content package is validated and the required communication/review path is complete.

**Required input:** accepted content package; recipient/audience; channel and disclosure constraints; required review/approval status; date/version; requested recipient action or acknowledgement, if any.

**Expected output:** a concise communication/handoff that separates confirmed facts, interpretations, recommendations, unknowns, pending actions, and the owner of each next step. It must not imply approval or publication authority that is absent.

**Validation:** Communication checks clarity, completeness, audience fit, uncertainty disclosure, and fidelity to the source package; the recipient checks relevance and identifies any missing information.

**Error / incomplete / conflict handling:** correct material miscommunication through a traceable update. If the recipient identifies a factual discrepancy, route it to the originating content owner; do not independently rewrite the underlying decision.

**Completion evidence:** sent communication or recorded internal handoff, with date, recipient/audience, content/source version, required acknowledgement, and any follow-up owner. Communication itself does not authorize publication or external disclosure.

### INT-10 — Continuity ↔ Knowledge / workflows: context recovery and current-state navigation

**Direction A — Continuity → Resuming workflow/person (recovery package)**

**Owner:** Continuity  
**Producer:** Continuity  
**Consumer:** designated resuming workflow owner/person  
**Purpose and scope:** provide a navigable recovery package so work can resume without treating historical summaries as authoritative current facts.

**Transfer trigger:** a new session or handoff begins, work is interrupted, context is lost, or a prior decision/task state must be recovered.

**Required input:** project/task identifier and boundary; canonical repository/source references and relevant refs/versions; last verified state and timestamp; decisions, constraints, approvals, unresolved questions with status/provenance; completed and pending steps; blockers, risks, and required live checks; distinction between historical summary and live-verified state.

**Expected output:** a recovery record containing canonical locations, provenance, confidence/currentness, completed/pending steps, blockers, and a proposed next step explicitly marked as requiring authorization or live verification where applicable.

**Validation:** the receiving owner checks project boundaries, resolvability of references, explicit versions/statuses, and whether the next step is still current and authorized.

**Error / incomplete / conflict handling:** mark inaccessible/stale references unverified; do not reconstruct missing decisions as facts. Return material state conflicts for reconciliation against canonical sources.

**Completion evidence:** acknowledged recovery record or a specific deficiency/unverified-items list, with state timestamp and recipient disposition.

**Direction B — Knowledge / relevant workflow owner → Continuity (canonical state and decision update)**

**Owner:** the owner of the canonical source or relevant workflow for the supplied information  
**Producer:** Knowledge or the relevant workflow owner, as identified per record  
**Consumer:** Continuity  
**Purpose and scope:** supply authoritative references and verified current-state updates needed to maintain an accurate recovery/navigation record. Continuity does not become the source of truth for those facts.

**Transfer trigger:** a canonical source, decision, approval, task status, or blocker materially changes, or Continuity requests live re-verification.

**Required input:** project/task identifier; canonical source and exact ref/version; verified fact/status/decision; verification date and responsible owner; applicable scope; superseded state reference where relevant; unresolved conflicts and limits.

**Expected output:** a source-linked state update that identifies what changed, what remains unresolved, and which prior state it supersedes (if any).

**Validation:** Continuity checks that source authority, exact reference/version, verification date, scope, and responsible owner are explicit; it does not independently upgrade an unverified statement to verified.

**Error / incomplete / conflict handling:** return updates lacking provenance or exact status; preserve contradictory records and request reconciliation from the relevant source owners. Do not resolve source conflicts by choosing the newest summary alone.

**Completion evidence:** accepted state update linked to the recovery record, or recorded deficiency/conflict notice with the responsible source owner.

### INT-11 — Implementation ↔ Function owners: realization requirements and implementation evidence

**Direction A — Function owner → Implementation (requirements and acceptance expectations)**

**Owner:** designated owner of the relevant function  
**Producer:** relevant function owner  
**Consumer:** Implementation owner  
**Purpose and scope:** provide normative requirements and acceptance expectations for realization. Implementation does not acquire authority to redefine the function.

**Transfer trigger:** a function is selected for realization, requirements change, or a dependency/acceptance condition changes.

**Required input:** function and requirement identifiers; intended behavior and boundaries; logical inputs/outputs and exception conditions; applicable policies, standards, and authority constraints; dependencies; acceptance and verification expectations; distinction between mandatory requirements and proposals; current decision/status.

**Expected output:** a versioned requirements/acceptance package with traceable identifiers, scope, constraints, and open questions.

**Validation:** Implementation checks completeness, internal consistency, dependencies, and feasibility; ambiguities are returned to the function owner rather than silently interpreted as normative requirements.

**Error / incomplete / conflict handling:** return unclear/conflicting requirements with specific questions. Technical convenience must not silently alter normative requirements.

**Completion evidence:** acknowledged requirements package or recorded deficiency/clarification request, with exact version and owner.

**Direction B — Implementation → Function owner (realization status and evidence)**

**Owner:** designated Implementation owner  
**Producer:** Implementation  
**Consumer:** relevant function owner  
**Purpose and scope:** report how requirements have actually been realized and provide evidence for status claims. Documentation or a proposal alone is not evidence of implementation or integration.

**Transfer trigger:** implementation, integration, testing, or release review reaches a reportable state; or a material limitation/dependency changes.

**Required input:** requirement identifiers and accepted version; implementation artifact/procedure and exact location/version; technical/operational design and dependencies; actual status (conceptual, documented, implemented, integrated, verified); test/run evidence and scope where available; known limitations, failure modes, and unimplemented requirements.

**Expected output:** a traceable realization record mapping each requirement to status and supporting evidence, with gaps, limitations, and non-implemented items explicit.

**Validation:** the function owner checks preservation of functional intent and boundaries; Implementation checks that each status claim is supported by actual artifacts and test/run evidence. Integration and verification are reported separately from implementation.

**Error / incomplete / conflict handling:** return unsupported status claims for evidence or downgrade. Resolve technical trade-offs with the function owner; protected/external changes remain subject to Governance authorization.

**Completion evidence:** acknowledged requirement-to-realization trace with artifact/version references, evidence, limitations, and acceptance/open-issue disposition by the function owner.

### INT-12 — Workflow → Governance → Workflow: pre-action authority decision

**Direction A — Workflow → Governance (action-specific authorization request)**

**Owner:** Governance for the authority decision; the requesting workflow remains accountable for request accuracy and completeness  
**Producer:** requesting workflow / designated action owner  
**Consumer:** Governance or the authority designated by Governance  
**Purpose and scope:** submit one specific proposed atomic action for a pre-action ALLOW/STOP decision under Governance §6. This contract operationalizes that control; it does not create a parallel approval policy or grant authority to the workflow.

**Transfer trigger:** before each separate external or state-changing action, and before an action that may produce external side effects or cross a protected project/system boundary.

**Required input:**
- unique request identifier and exact proposed atomic operation;
- requesting actor and accountable action owner;
- project/system/repository, branch/ref, file/resource, environment, and exact target object;
- intended effect, scope, expected outcome, and automatic side effects (including CI, notifications, integrations, publication, or deployment);
- source of claimed authority: exact user instruction or applicable standing decision/rule, with date, scope, and reference;
- action type (read, create, edit, commit, push, merge, delete, publish, deploy, settings/permissions change, or other precisely named operation);
- impact, reversibility, risk, recovery/rollback possibility, and dependencies;
- relevant current-state evidence and project-specific restrictions;
- adjacent or subsequent operations explicitly excluded from this request.

**Expected output:** an action-specific decision record with exactly one decision: **ALLOW** or **STOP**. It identifies the request and reviewed scope; applicable rule/source and authority basis; rationale; permitted action and precise limits; required conditions, safeguards, approvals, or verification; validity period or expiry/recheck trigger where applicable; and actions that remain unauthorized. ALLOW applies only to the named atomic action and stated boundaries.

**Validation:** Governance verifies current authoritative rules and project constraints, explicit authority, exact match between permission and proposed operation/object/environment, side effects, reversibility, and separate approvals. Missing, stale, ambiguous, or conflicting authority results in STOP. The workflow checks that the decision matches the request and does not exceed its scope.

**Error / incomplete / conflict handling:** incomplete requests receive a specific clarification request or STOP; conflicting authority sources are preserved and escalated under Governance. No action is performed while STOP or unresolved. ALLOW for one action does not authorize a later commit, push, merge, publication, deployment, deletion, or other distinct operation; each requires its own pre-action check and explicit authority. PR creation remains prohibited without exception.

**Completion evidence:** request record, exact Governance decision and applicable source/version, conditions and scope, timestamp, and workflow record stating whether the named action was performed, blocked, or not attempted. Post-action verification is linked separately; a decision record is not proof that the action occurred.

**Direction B — Governance → Workflow (decision and constraints)**

**Owner:** Governance  
**Producer:** Governance / designated authority  
**Consumer:** requesting workflow / action owner  
**Purpose and scope:** return the binding pre-action decision and constraints for the exact request received.

**Transfer trigger:** Governance completes review of a valid action-specific request or revises/withdraws a prior decision before execution.

**Required input:** request identifier and submitted action scope; current applicable rules and project restrictions; verified authority basis; review findings and unresolved limitations.

**Expected output:** the decision record described above, explicitly stating ALLOW or STOP, the single action covered, all conditions and limits, expiry/recheck triggers, rationale, and what remains unauthorized.

**Validation:** the workflow checks request/decision identity, exact action/object/environment match, decision status, conditions, and currency immediately before execution. Any mismatch or material state change means STOP and renewed review.

**Error / incomplete / conflict handling:** missing or mismatched decision, expired conditions, changed scope, or new side effects invalidate reliance on the decision; return to Governance. The workflow must not infer ALLOW from silence, prior approvals, or technical access.

**Completion evidence:** acknowledged decision record linked to the request, followed by a verified action result or recorded STOP/non-execution disposition.

### INT-13 — Project Registry → Knowledge: external project identity and knowledge provenance

**Owner:** Knowledge for source authority, provenance, retrieval, and knowledge-transfer decisions; Project Registry record owner for accuracy of supplied metadata  
**Producer:** Dasha Project registry maintainer, using `projects/PROJECT-REGISTRY.md`; the external project owner remains authoritative for project content and source-level facts  
**Consumer:** Knowledge  
**Purpose and scope:** provide project identity and boundary metadata needed to identify the correct external source of truth and assess whether project material may be retrieved, used, or transferred into Dasha's knowledge base. External project repositories remain canonical for their own facts, decisions, code, data, and artifacts.

**Transfer trigger:** a project is registered or materially changes identity, ownership, canonical source, integration status, boundaries, or transfer conditions; or Knowledge begins retrieval/transfer involving an external project.

**Required input from `projects/PROJECT-REGISTRY.md` (for registered public projects; absent or private fields remain unknown):**
- stable project identifier and name; purpose and scope/boundaries;
- canonical repository/source and exact relevant ref/version where applicable;
- accountable project owner and source/record maintainer;
- integration status and relationship to Dasha, if any;
- explicit statement of what knowledge may be retrieved, referenced, or transferred into shared Dasha materials, and what remains project-local;
- verification, provenance, review, and approval requirements for transfer;
- restrictions on sensitive data, private materials, secrets, or other non-transferable content;
- record status/version, last verification date, and provenance for material fields.

**Expected output:** a source-linked project-context package distinguishing verified metadata from unknown, stale, or unverified fields. Knowledge uses it to scope retrieval, then independently verifies source authority, provenance, currency, and transfer permission under Knowledge Management. Registry metadata alone does not prove external project contents or current state.

**Validation:** Knowledge checks record authority and currency for the intended use; resolvability of canonical source/ref; clarity of project boundaries and owner; explicit transfer permissions; and whether provenance/verification requirements can be met. Knowledge retains responsibility for source selection and for deciding whether each item is fit for use or transfer.

**Error / incomplete / conflict handling:** if no authoritative registry record is designated or available, mark metadata unregistered/unknown and obtain canonical source and boundary information from an authorized source before relying on it. Do not guess owner, repository, status, or transfer permission. If registry metadata conflicts with the external project's canonical source or an applicable decision, preserve both references, suspend affected retrieval/transfer, and resolve authority through the responsible owner and Governance as needed. No material is silently imported into shared knowledge.

**Completion evidence:** source-linked project-context package, exact registry record/version (or explicit unregistered/unknown status), Knowledge provenance/authority assessment, and recorded disposition for retrieval/transfer: accepted, limited, rejected, or pending clarification.

### INT-14 — Project Registry → Governance: project boundaries and authority context

**Owner:** Governance for authority and action decisions; Project Registry record owner for accuracy of supplied metadata  
**Producer:** Dasha Project registry maintainer, using `projects/PROJECT-REGISTRY.md`; the external project owner remains authoritative for project content and source-level facts  
**Consumer:** Governance  
**Purpose and scope:** provide project identity, ownership, boundary, and constraint metadata so Governance can assess a proposed action involving an independent external project. Project Registry describes context; it never grants permission or expands anyone's authority.

**Transfer trigger:** a project is registered or its owner, canonical source, boundaries, permitted interaction, approval route, or risk constraints materially change; or Governance reviews an action affecting that project.

**Required input from `projects/PROJECT-REGISTRY.md` (for registered public projects; absent or private fields remain unknown):**
- stable project identifier, name, purpose, and scope/boundaries;
- canonical repository/source and current verified ref/version;
- project owner, authorized maintainers, and designated approver(s), with basis and scope of each role;
- integration relationship/status with Dasha, if any;
- actions permitted, prohibited, or requiring separate approval, each with explicit scope and conditions;
- boundaries for reading, editing, committing, pushing, merging, deleting, publishing, deploying, and changing settings/permissions;
- data-handling, confidentiality, disclosure, and transfer constraints;
- external dependencies, affected systems/environments, and known side effects;
- required approvals, verification, rollback, and escalation routes;
- record status/version, verification date, and provenance for material fields.

**Expected output:** a traceable project-authority context package distinguishing verified restrictions and approval routes from missing or unverified information. Governance uses it as context under Governance §6 and independently confirms explicit user authorization and applicable rules for each atomic action.

**Validation:** Governance checks record authority, currency, provenance, project boundary, owner/approver role and scope, and consistency with canonical project sources and current instructions. A registry entry or listed permitted action is not itself user authorization for a particular operation.

**Error / incomplete / conflict handling:** where no authoritative registry record is designated or available, treat project identity, roles, and constraints as unknown until verified from an authorized source; do not infer permission from technical access or absence of a prohibition. If registry data conflicts with the canonical project source, explicit user instruction, or Governance, stop the affected action and resolve the conflict with the responsible authority. Registry metadata cannot override an explicit prohibition or authorize an external change.

**Completion evidence:** source-linked project-authority context package, exact registry record/version (or explicit unregistered/unknown status), Governance applicability assessment, and—where an action is proposed—the separate INT-12 request and ALLOW/STOP decision record.

### INT-15 — Evidence → Learning: substantiation findings for competency decisions

**Owner:** Evidence  
**Producer:** Evidence  
**Consumer:** Learning  
**Purpose and scope:** provide Learning with a bounded assessment of whether claims and supporting material used in a competency decision are adequately substantiated. Evidence assesses the support for claims; Learning interprets those findings within its competency model and remains solely responsible for competency-level decisions. This contract does not transfer normative E0–E5 ownership from the current Knowledge Management source.

**Transfer trigger:** Learning requests substantiation of evidence supporting a competency decision, or Evidence materially revises an assessment because source material, provenance, scope, contradictions or other relevant conditions have changed.

**Required input:**
- claim, competency-area and learning-objective identifiers, where available;
- exact claim(s) to be substantiated and their scope;
- supporting source/artifact references, versions, provenance and relevant dates;
- relevant context supplied by Knowledge, including retrieval scope and known source limitations;
- applicable Evidence method or assessment criteria and version;
- known counterevidence, contradictions, missing premises and uncertainty;
- intended use and decision context, without asking Evidence to assign a competency level.

**Expected output:** the Assessment Record reference and recipient disposition as defined in §2.3, identifying the exact claim revision and scope assessed; source relevance and provenance; sufficiency and completeness; corroboration and counterevidence; contradictions and uncertainty; substantiation status; limitations, reassessment triggers and reviewer status. The package reports evidential findings, not a competency score or level.

**Validation:** Learning checks that the assessed claims correspond to the competency decision under consideration, that source and artifact references are traceable, that the scope and limitations are visible, and that the Evidence status is not being mistaken for a competency level. Learning integrates the findings with measured outcomes and its own competency criteria.

**Error / incomplete / conflict handling:** return mismatched claims, missing source references or unclear scope for clarification. Preserve conflicting evidence and competing assessments; do not silently discard counterevidence or convert an inconclusive result into support. If substantiation is pending, disputed or incomplete, Learning records that limitation and does not present the affected claim as fully established.

**Completion evidence:** accepted substantiation package linked to the relevant claim and competency context, with source/version references, Evidence assessment date and reviewer status, plus a Learning disposition such as accepted for interpretation, returned for clarification, or excluded with reason.

### INT-16 — Evidence → Evaluation: bounded substantiation context

**Owner:** Evidence — owner of the outgoing substantiation-context handoff. Evaluation is the receiving function and determines whether and how the supplied context is relevant to its specific evaluation.  \
**Producer:** Evidence  \
**Consumer:** Evaluation  \
**Purpose and scope:** provide Evaluation with a bounded, traceable substantiation context when a specific evaluation depends on claims or supporting material already assessed by Evidence. The transfer helps Evaluation understand the claim's scope, source basis, substantiation status and limitations. It does not transfer Evidence's decision authority, make Evidence responsible for measurement, or allow Evaluation to replace the substantiation verdict.

**Transfer trigger:** Evaluation requests substantiation context for a claim used in a defined evaluation; Evidence completes or materially revises an assessment relevant to an active evaluation; or a material change to the claim, source set, scope or limitations affects that evaluation.

**Required input:**
- evaluation/test identifier, subject and intended use;
- stable claim identifier and exact claim wording/scope;
- Evidence assessment identifier, date/version and substantiation status;
- supporting source/artifact references, versions and provenance;
- relevant findings on relevance, sufficiency, completeness and corroboration;
- known counterevidence, contradictions, uncertainty, exclusions and limitations;
- explicit statement of what was not assessed or remains inconclusive.

**Expected output:** the Assessment Record reference and a recipient disposition as defined in §2.3, tied to the evaluation and exact claim revision. Evaluation records whether the package is accepted for the stated context, excluded with a reason, or pending clarification. Evaluation continues to apply criteria supplied by Learning and Quality and reports measured performance independently; it does not convert an Evidence status into a performance result or competency level.

**Validation:** Evaluation checks that the claim and evidence scope match the intended evaluation, that source references and limitations are traceable, and that substantiation status is not mistaken for a measured result. Evidence checks that the transferred package faithfully represents its assessment and does not imply a performance conclusion. Learning receives Evidence and Evaluation findings as distinct inputs for any competency decision.

**Error / incomplete / conflict handling:** return mismatched identifiers, unclear claim scope, missing source references or material provenance gaps for clarification. Preserve conflicting evidence and competing assessments. A pending, disputed or inconclusive Evidence status must remain explicit; Evaluation must not silently treat it as substantiated or unsupported, and must not infer a measurement result from it.

**Completion evidence:** acknowledged evidence-context package linked to the evaluation/test and claim IDs, with Evaluation's disposition (accepted for context, excluded with reason, or pending clarification) and any follow-up owner.

## 5. Cross-functional rules

1. Governance applies to every System mechanism, cross-cutting function, and external or state-changing action. Technical access does not grant authority.
2. Knowledge records where information comes from and how it is retrieved; Evidence assesses whether a claim is substantiated.
3. Learning owns the competency model and is the approved transition target owner for normative E0–E5 definitions. This stage does not transfer those definitions: Knowledge Management remains the current normative source until a separate transfer decision and synchronized canonical-source updates. Competency registers record actual levels and supporting evidence within their domain.
4. Quality defines standards; Evaluation determines how an actual result performs against those standards.
5. Evaluation applies competency criteria supplied by Learning and applicable quality standards supplied by Quality; it reports measured performance, method, conditions and limitations to Learning, and deviations against quality standards to Quality. Where a specific evaluation depends on claims already assessed by Evidence, Evidence may transfer bounded substantiation context to Evaluation under INT-16; this does not make Evidence responsible for measurement or Evaluation responsible for substantiation. Evidence independently reports its findings to Learning. Learning interprets the Evidence and Evaluation inputs as distinct contributions within its competency model and criteria, then alone makes and records the competency-level decision. Evaluation does not assign or promote a level; Evidence does not measure performance or assign a level; Quality does not make competency decisions. Neither an Evaluation result nor an Evidence status automatically assigns or promotes a level.
6. Quality defines standards and reviews process conformance; it does not replace Evidence's generic substantiation assessment or Learning's competency decision.
7. Error Management coordinates correction and prevention; the owner of the affected function remains responsible for its normative content.
8. Continuity is a navigation and recovery mechanism, not a current-fact database.
9. Implementation status must be stated separately from conceptual or documentary status.
10. Project facts and artifacts remain in the corresponding project's own source of truth.
11. A documented interface is not proof of a technical integration.
12. End-to-end task integrity is maintained through Workflow and the defined interface contracts: preserve the original task and subject identifiers, carry forward source scope and limitations, require consumer acknowledgement or a specific deficiency notice, and reconcile the final answer against the substantiated claims and measured results. Workflow coordinates the sequence; Knowledge, Evidence, Quality and Evaluation retain their own validation responsibilities. This is a process responsibility, not a separate mechanism or R&QC replacement component.

## 6. Ownership decisions to reconcile in canonical documentation

| Topic | Target owner | Required alignment |
|---|---|---|
| E0–E5 normative definitions | Learning (approved transition target owner) | No transfer in this stage. Knowledge Management remains the current normative source; any later transfer requires a separate explicit decision and synchronized source updates |
| Claim substantiation | Evidence | Assess the support for claims and transfer substantiation findings to Learning without assigning competency levels |
| Competency model, criteria and level decisions | Learning | Define competency requirements and interpret measured results plus substantiation findings; retain normative E0–E5 in the current source until separately authorized |
| Quality standards and audit methodology | Quality | Define process/acceptance standards and review conformance without taking over generic substantiation or competency decisions |
| Evaluation methodology and measured results | Evaluation | Measure performance against approved criteria and report reproducible results without deciding competency levels |
| Retrieval and knowledge lifecycle | Knowledge | Retain source authority, provenance, retrieval, application and refresh responsibilities; do not assign normative competency levels or claim-substantiation decisions to Knowledge |
| Technical realization | Implementation Layer | Do not present Implementation as a peer System mechanism |

## 7. Implementation and verification status

This Matrix records the target interface model approved as the basis for transition on 21.12.2026. It remains a Draft pending practical validation; it does not amend normative Architecture 2 and is not evidence of implementation.

The current repository contains extensive documentation and selected repository automation. A separate executable Knowledge Router, Knowledge Index, Evidence Engine, Evaluation Engine, or general integration bus has not been confirmed in the inspected repository snapshot.

Each interface must be assigned one of the following realization states independently:

- Conceptually defined
- Documented
- Implemented
- Integrated
- Verified

Do not infer a higher state from a lower one.

## 8. Open decisions

**Resolved target disposition:** the approved transition target model does not retain Retrieval & Quality Control (R&QC) as a separate grouping or coordinating component. Its five source responsibilities are allocated to Knowledge, Evidence, Quality and Evaluation; end-to-end handoff integrity is maintained through Workflow and the interface contracts in this matrix. Architecture 2, §1.5, remains the historical canonical source until that document is separately revised.

1. Canonical location and minimum content are established in this branch at `projects/PROJECT-REGISTRY.md`, owned by Dasha Project. This does not mean every external project is registered: private or unverified records remain unknown/unregistered. INT-13 and INT-14 remain logical contracts; the register does not itself implement automated handoffs or grant authority.
2. The minimum persistent Claim Record, Source Package, Assessment Record and Recipient Disposition are defined in §2.3. The remaining work is to validate their use across INT-01, INT-02, INT-15 and INT-16; this does not establish or require a separate Evidence database or engine.
3. Evaluation Protocol v1.1 is already Approved, and Baseline B has a reviewer-accepted PASS within its declared scope. The remaining decision is how to verify and record the operational Quality → Evaluation → Quality/Learning handoff before any future Baseline C; do not create a duplicate Evaluation Protocol.
4. Specify technical interfaces only after functional ownership, minimum records, dependencies and operational need are confirmed.
5. Define the minimum task-level Workflow handoff record and recipient acknowledgement needed to preserve task/subject identity, source scope/version, limitations, status, unresolved deficiencies and final disposition. Workflow remains a coordination responsibility, not a separate System mechanism.
6. Assign an accountable, task-specific Implementation owner for each approved realization work package before technical work begins. Function owners retain authority over requirements and acceptance; no named Implementation owner was identified in the inspected sources.

## 9. Acceptance criteria

The matrix may be submitted for an explicit architecture decision when:

- every mechanism has one clear primary responsibility;
- no mechanism claims another mechanism's normative authority;
- all material handoffs have defined information contracts;
- structural blocks are distinguished from functional mechanisms;
- documentation, implementation, integration and verification are not conflated;
- open decisions are explicitly retained rather than silently resolved.
