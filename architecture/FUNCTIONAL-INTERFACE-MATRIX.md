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

- **Owner** is accountable for the completeness and correctness of the outgoing handoff. For a two-way exchange, accountability follows the producer for each direction; the two directions are specified separately under the same contract ID.
- **Producer** prepares and transfers the information. **Consumer** receives it and is responsible for validating it for the stated purpose.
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

**Owner:** Error Management for intake, coordination, and closure tracking; the affected function remains owner of its own correction.  
**Producer / Consumer:** any function may raise an error; Error Management coordinates intake and disposition; affected functions return analysis and correction evidence.  
**Purpose and scope:** ensure errors are recorded, assessed, corrected by the responsible owner, and addressed to reduce recurrence. Error Management does not independently authorize changes to protected systems.

**Transfer trigger:** an error, suspected error, near miss, recurring failure, or material inconsistency is detected; or a corrective action is completed and requires closure review.

**Required input:**
- unique error/incident identifier, reporter, date, and affected function/project;
- observed behavior or discrepancy and expected behavior/source;
- reproduction steps or available trace/artifact;
- impact, scope, severity, and confidence;
- immediate containment already performed, if any, with authorization basis where relevant;
- suspected cause clearly distinguished from confirmed cause;
- related prior errors or recurrence references.

**Expected output:** an error record with classification, assigned functional owner, investigation/correction actions, prevention measure, verification requirement, and closure status. The affected function supplies the actual correction; Error Management coordinates and tracks it.

**Validation:** Error Management checks that the report is actionable, impact and severity are justified, evidence is retained, ownership is assigned, and the proposed correction does not exceed authority. The affected function checks technical/professional correctness of its own correction.

**Error / incomplete / conflict handling:** request missing reproduction/context details; retain uncertainty where cause is unknown; escalate disagreements over severity or ownership. If correction requires an external or protected change, apply Governance before acting. Do not mark an error closed solely because a fix was proposed.

**Completion evidence:** linked error record, root-cause status, corrective/preventive action, authorized change evidence where relevant, verification result, and explicit closure rationale by the designated owner/reviewer.

### INT-09 — Communication ↔ All mechanisms and cross-cutting functions: status and handoff

**Owner:** the originating function owns factual accuracy of its content; Communication owns clarity and completeness of the communication handoff.  
**Producer / Consumer:** any function may originate information; Communication structures the handoff; the intended receiving function or user consumes it.  
**Purpose and scope:** make material status, results, uncertainty, limitations, decisions, and next steps understandable without changing the underlying facts or authority.

**Transfer trigger:** a material status/result/decision must be reported, a user-facing response is due, a handoff occurs, or a change affects previously communicated information.

**Required input:**
- originating function and responsible owner;
- subject, intended audience, and purpose;
- current status and relevant date/version;
- facts, results, decisions, and source references as appropriate;
- uncertainty, limitations, assumptions, and unresolved questions;
- actions taken, actions not taken, and next-step owner where applicable;
- confidentiality and disclosure constraints.

**Expected output:** a concise, audience-appropriate communication or handoff that accurately separates confirmed facts, interpretations, recommendations, unknowns, and pending actions.

**Validation:** the originator checks factual accuracy and scope; Communication checks clarity, completeness, audience fit, uncertainty disclosure, and absence of unsupported claims or implied approvals.

**Error / incomplete / conflict handling:** return unclear or unsupported statements to the originating owner. If sources or functions disagree, report the disagreement and its status rather than silently selecting a version. Correct material miscommunication through a traceable update.

**Completion evidence:** sent/published communication or recorded internal handoff, with date, recipient/audience, source/status references, and any required acknowledgement. Communication itself does not authorize publication or external disclosure.

### INT-10 — Continuity ↔ Knowledge / workflows: context recovery and current-state navigation

**Owner:** Continuity for recovery package integrity; Knowledge or the relevant workflow owner for the accuracy of its canonical source/current state.  
**Producer / Consumer:** Continuity prepares recovery information; Knowledge and workflow owners supply or validate canonical references and current task state.  
**Purpose and scope:** restore work context and identify the verified next step without treating old summaries as authoritative current facts.

**Transfer trigger:** a new session or handoff begins, work is interrupted, context is lost, or a prior decision/task state must be recovered.

**Required input:**
- project/task identifier and boundary;
- canonical repository/source references and relevant refs/versions;
- current verified state and verification timestamp;
- decisions, constraints, approvals, and unresolved questions with their status and source;
- completed and pending steps;
- known blockers, risks, and required next-step checks;
- explicit distinction between historical summary and live-verified state.

**Expected output:** a recovery package that enables the receiving workflow/person to resume safely, including canonical locations, decision provenance, current-state confidence, and a concrete next step. It must identify anything requiring live re-verification.

**Validation:** the receiving owner checks that links resolve, refs/versions are explicit, statuses are not presented as current without verification, project boundaries are respected, and the proposed next step remains authorized.

**Error / incomplete / conflict handling:** mark inaccessible or stale references as unverified; return conflicting task states for reconciliation against the canonical source; do not reconstruct missing decisions as facts. Re-verify live external state before actions that depend on it.

**Completion evidence:** accepted recovery record with source refs, state timestamp, completed/pending step list, and receiving owner acknowledgement or a recorded list of unresolved verification needs.

### INT-11 — Implementation ↔ Function owners: realization requirements and implementation evidence

**Owner:** the relevant function owner for normative requirements; Implementation owner for technical/operational realization records.  
**Producer / Consumer:** function owners provide requirements and acceptance expectations; Implementation returns realization status and evidence.  
**Purpose and scope:** translate functional contracts into documents, procedures, platform capabilities, automation, code, integrations, and tests without transferring normative ownership to the implementation team or layer.

**Transfer trigger:** a function is selected for realization, implementation scope changes, a dependency changes, or a test/release review requires updated implementation evidence.

**Required input from function owner:**
- function and requirement identifiers;
- intended behavior, boundaries, inputs, outputs, and exception conditions;
- applicable policies, standards, and authority constraints;
- dependencies and expected interaction with other functions;
- acceptance criteria and verification expectations;
- explicit distinction between mandatory requirements and proposals.

**Required input from Implementation:**
- implementation artifact/procedure and exact location/version;
- technical or operational design and dependencies;
- actual status (conceptual, documented, implemented, integrated, verified);
- test/run evidence and scope, where available;
- known limitations, failure modes, and unimplemented requirements.

**Expected output:** a traceable realization record mapping each requirement to its implementation status and supporting evidence, with gaps and limitations explicit. A document or design proposal alone must not be reported as implemented or integrated.

**Validation:** function owner checks that the realization preserves functional intent and boundaries; Implementation owner checks that status claims are supported by actual artifacts and test/run evidence. Integration and verification are reported separately from implementation.

**Error / incomplete / conflict handling:** return ambiguous requirements to the function owner; return unsupported status claims to Implementation for evidence or downgrade. Resolve technical trade-offs with the function owner; do not let technical convenience silently alter normative requirements. Any external or protected change remains subject to Governance authorization.

**Completion evidence:** requirement-to-realization trace, exact artifact/version references, status and test/run evidence where applicable, recorded limitations, and acceptance or open-issue disposition by the responsible function owner.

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
