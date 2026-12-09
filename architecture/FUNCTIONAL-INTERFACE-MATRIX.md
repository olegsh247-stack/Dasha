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

Interfaces describe information passed between functions. They do not imply that a software API or automated message bus currently exists.

| Producer → Consumer | Information exchanged | Purpose |
|---|---|---|
| Knowledge → Evidence | Claim context, source references, provenance, retrieval scope, timestamps and limitations | Enable assessment of whether a claim is adequately supported |
| Evidence → Knowledge | Evidence status, corroboration, conflicts, rejected sources, uncertainty and review triggers | Improve knowledge records and future retrieval |
| Knowledge ↔ Learning | Learning materials, source updates, learning outcomes, competency evidence references and identified knowledge gaps | Keep learning grounded in current knowledge while preserving Learning ownership |
| Governance → All mechanisms | Permission decision, constraints, scope, approval state and prohibited actions | Ensure every action remains within authority |
| Quality → Evaluation | Applicable standards, criteria, thresholds, review method and acceptance conditions | Ensure evaluation measures the agreed quality requirements |
| Evaluation → Quality | Results, deviations, failure patterns, regression evidence and acceptance outcome | Support quality review and improvement |
| Evaluation → Learning | Demonstrated strengths, competency gaps, assessment evidence and reassessment needs | Inform learning without automatically promoting competency levels |
| Error Management ↔ All mechanisms | Error report, impact, cause, corrective action, prevention measure and closure evidence | Ensure errors are corrected and recurrence is addressed |
| Communication ↔ All mechanisms | Status, result, uncertainty, limitation, handoff and user-facing explanation | Make system activity understandable and actionable |
| Continuity ↔ Knowledge / workflows | Canonical references, decision history, current task state, verified next step and recovery instructions | Restore work without treating stale summaries as current facts |
| Implementation ↔ Function owners | Requirements, inputs, outputs, dependencies, technical status, test evidence and limitations | Realize functions without changing their normative ownership |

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
