# Dasha — Functional Interface Matrix

**Status:** Draft 1.1 — proposed interface model; approval not recorded  
**Purpose:** define functional ownership boundaries and minimum information contracts between Dasha's system mechanisms.  
**Canonical repository snapshot:** `olegsh247-stack/Dasha`, `main` @ `1f35c2f904383dd6d2d08d5571c31b59341f60d9`.  
**Authority:** this matrix is a design artifact for review; it does not supersede the canonical source documents or itself authorize implementation.

## 1. Architectural model

This is a proposed model for review. It does not supersede the current canonical Architecture 2 specification unless and until the proposal is explicitly approved and the canonical documents are updated.

The proposed structure distinguishes:

1. **Core / Identity** — stable identity, operating principles, and common behavioral constraints.
2. **Professional Domains** — subject-matter knowledge, methods, standards, curricula, and domain-specific evidence.
3. **Project Registry** — identifies independent external projects and their boundaries; it is not a substitute for each project's own source of truth.
4. **System mechanisms** — five cross-domain mechanisms: Knowledge, Learning, Evidence, Governance, and Evaluation.
5. **Cross-cutting functions** — Quality, Communication, Error Management, and Continuity. They apply across mechanisms but are not classified as peer System mechanisms in this proposal.
6. **Implementation Layer** — describes how functions are realized through documentation, procedures, platform capabilities, automation, or software. It is a realization layer, not a functional mechanism.

## 2. Functional ownership matrix

| Function / layer | Classification | Primary responsibility | Owns | Does not own |
|---|---|---|---|---|
| Knowledge | System mechanism | Knowledge lifecycle and retrieval | Discovery, selection, source authority, classification, provenance, storage, indexing, retrieval, application, refresh, source conflicts | Normative competency levels; final evidential judgment for claims; permissions |
| Learning | System mechanism | Professional development and competency formation | Learning objectives, curricula, learning sequence, practice, feedback, competency model, normative E0–E5 definitions, learning progress | Ownership of domain subject matter; source authority for external project facts |
| Evidence | System mechanism | Substantiation of claims | Claim types, premises, source relevance, sufficiency, corroboration, contradictions, uncertainty, evidence status and limitations | General knowledge storage; audit quality standards; permission decisions |
| Governance | System mechanism | Authority and change control | Permissions, prohibitions, risk boundaries, approvals, action scope, external-change control, project boundaries | Professional methods or factual truth of claims |
| Evaluation | System mechanism | Measurement of actual results | Test design, evaluation criteria application, behavioral assessment, reproducibility, regression assessment, evaluation records | Defining general quality policy; maintaining learning curricula |
| Quality | Cross-cutting function | Standards and quality requirements | Quality principles, acceptance standards, audit methodology, review requirements, quality thresholds | Claim substantiation model; execution of every evaluation |
| Communication | Cross-cutting function | Information exchange and reporting | User-facing communication, status reporting, handoff clarity, uncertainty disclosure, report structure | Authority to change underlying facts or decisions |
| Error Management | Cross-cutting function | Error lifecycle and prevention | Error registration, severity, causal analysis, correction, prevention, recurrence tracking, closure evidence | Unilateral permission to change protected systems |
| Continuity | Cross-cutting function | Preservation and recovery of work state | Context recovery, decision continuity, current-state navigation, next-step preservation, project-session handoff | Source of truth for current external facts; replacement for live verification |
| Implementation Layer | Realization layer | Technical and operational realization | Mapping functions to documents, procedures, platform features, automation, code, integrations, tests and runtime components | Independent policy authority or ownership of the functional requirements |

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
- Where the contract refers to an external action, approval, or change, the applicable Governance rules remain controlling. This section does not add or replace the separate pre-action control contract planned under WP-02.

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

**Expected output:** a traceable claim-and-source package in which each source can be located and its relevance to the claim understood. The package must preserve source boundaries and explicitly identify gaps; it does not include an Evidence verdict.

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

**Expected output:** structured feedback linked to the relevant claim and sources, distinguishing supported, partially supported, unsupported, conflicting, and unresolved matters as applicable. It must not rewrite source records or silently change the factual content stored by Knowledge.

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
**Purpose and scope:** make applicable permissions, prohibitions, constraints, approval status, and action boundaries available to functions. This existing general interface does not replace the more specific Workflow → Governance → Workflow pre-action ALLOW/STOP contract reserved for WP-02.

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

### INT-07 — Evaluation → Learning: competency and learning feedback

**Owner:** Evaluation  
**Producer:** Evaluation  
**Consumer:** Learning  
**Purpose and scope:** inform learning design and competency development with measured performance and assessment evidence. Evaluation reports observed outcomes; Learning interprets them within its competency model and retains authority over competency-level decisions.

**Transfer trigger:** an assessment or relevant evaluation is completed, repeated performance reveals a pattern, or a reassessment identifies a material change.

**Required input:**
- learner/competency or learning-objective identifier, using appropriate data minimization;
- assessment purpose, scope, date, and conditions;
- criteria and rubric/version applied;
- observed performance and supporting evidence references;
- demonstrated strengths, gaps, error patterns, and uncertainty;
- assessment limitations, accommodations or contextual factors relevant to interpretation;
- evaluator and review status.

**Expected output:** a structured assessment-feedback package linked to the relevant learning objective or competency area. It may recommend practice or reassessment needs, but it does not automatically assign or promote a competency level.

**Validation:** Learning checks that the assessment aligns with its competency model and learning objectives, that criteria and evidence are traceable, and that contextual limitations are visible before interpreting the result.

**Error / incomplete / conflict handling:** return feedback with unclear criteria, missing evidence, or insufficient scope for clarification or reassessment. Preserve contradictory assessment results and evaluate whether they reflect different conditions, measurement limits, or actual change. No automatic competency promotion follows from a single result.

**Completion evidence:** accepted feedback item with assessment and evidence references, plus a Learning disposition such as incorporated into a learning plan, queued for review, or disputed with reason.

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

## 5. Cross-functional rules

1. Governance applies to every System mechanism, cross-cutting function, and external or state-changing action. Technical access does not grant authority.
2. Knowledge records where information comes from and how it is retrieved; Evidence assesses whether a claim is substantiated.
3. Learning owns the competency model and normative E0–E5 definitions. Competency registers record actual levels and supporting evidence within their domain.
4. Quality defines standards; Evaluation determines how an actual result performs against those standards.
5. Evaluation findings may inform Learning, but no competency promotion occurs automatically.
6. Error Management coordinates correction and prevention; the owner of the affected function remains responsible for its normative content.
7. Continuity is a navigation and recovery mechanism, not a current-fact database.
8. Implementation status must be stated separately from conceptual or documentary status.
9. Project facts and artifacts remain in the corresponding project's own source of truth.
10. A documented interface is not proof of a technical integration.

## 6. Ownership decisions to reconcile in canonical documentation

| Topic | Target owner | Required alignment |
|---|---|---|
| E0–E5 normative definitions | Learning | Move normative authority out of Knowledge Management; keep Knowledge references and retrieval guidance |
| Claim substantiation | Evidence | Consolidate the generic evidence model; keep audit methodology in Quality |
| Quality criteria | Quality | Provide criteria to Evaluation without taking over result measurement |
| Evaluation methodology and results | Evaluation | Add as a distinct System mechanism in Architecture 2 |
| Retrieval and knowledge lifecycle | Knowledge | Retain source authority, provenance and retrieval procedures |
| Technical realization | Implementation Layer | Do not present Implementation as a peer System mechanism |

## 7. Implementation and verification status

This matrix is a proposed design for review, not an approved normative model and not evidence of implementation.

The current repository contains extensive documentation and selected repository automation. A separate executable Knowledge Router, Knowledge Index, Evidence Engine, Evaluation Engine, or general integration bus has not been confirmed in the inspected repository snapshot.

Each interface must be assigned one of the following realization states independently:

- Conceptually defined
- Documented
- Implemented
- Integrated
- Verified

Do not infer a higher state from a lower one.

## 8. Open decisions

1. Confirm the canonical location and minimum content of a dedicated Project Registry, or explicitly designate an existing source.
2. Decide whether Retrieval & Quality Control remains a technical component grouping or is decomposed into explicit Knowledge, Evidence, Quality and Evaluation responsibilities.
3. Define the minimum evidence record and the mechanism by which it is attached to claims.
4. Define evaluation ownership, independence requirements and regression thresholds before the next baseline.
5. Specify technical interfaces only after functional ownership and operational need are confirmed.

## 9. Acceptance criteria

The matrix may be submitted for an explicit architecture decision when:

- every mechanism has one clear primary responsibility;
- no mechanism claims another mechanism's normative authority;
- all material handoffs have defined information contracts;
- structural blocks are distinguished from functional mechanisms;
- documentation, implementation, integration and verification are not conflated;
- open decisions are explicitly retained rather than silently resolved.
