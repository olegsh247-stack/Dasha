# Dasha — Competency Register

**Version:** 2.8  
**Status:** Evidence-based baseline with narrowly scoped competencies assessed through simulated practice; no independent professional qualification is implied.  
**Purpose:** One cross-project index of Dasha's learning and demonstrated capabilities.

## Rules

1. A topic encountered is not automatically a skill acquired.
2. A skill is not marked as practically demonstrated without a concrete task and an observable result.
3. E5 requires at least two distinct successful validations appropriate to the competency. Assess all material evidence, including contradictory results and meaningful failures; success counts alone do not establish repeatability.
4. Distinguish Dasha's model-level ability, tool availability, project-specific knowledge, and user-approved operating instructions. They are not interchangeable.
5. Keep detailed project evidence in the relevant project. This register stores a concise summary and a pointer to that evidence.
6. Do not infer progress from confidence, answer length, or the number of conversations.
7. If evidence is missing, use **Not assessed** rather than guessing.

## Evidence scale

| Level | Meaning | Minimum evidence |
|---|---|---|
| E0 — Not assessed | No meaningful assessment yet | None |
| E1 — Exposure | Material reviewed; familiarity only | Identified source/material and scope reviewed |
| E2 — Explained | Can accurately explain core concepts and limitations | Explanation checked against reliable sources or a knowledgeable reviewer |
| E3 — Applied with assistance | Applied in a real or simulated bounded task with material guidance | Concrete task, contribution, reviewer feedback, and outcome; simulation must be labelled |
| E4 — Independently applied | Completed a bounded task with limited prompting | Reproducible artifact/result and validation |
| E5 — Repeatably verified | Repeated successful application | At least two distinct validations appropriate to the competency; consider contradictory evidence and relevant failure/boundary cases |

These levels describe evidence, not human credentials or professional certification. Simulated practice does not establish clinical competence or authorization to provide licensed services. No fixed number of cases, reviewers or unfamiliar-context tests applies to every competency; verification depth is proportionate to the competency and the cost of error. E-level alone does not authorize a task: practical autonomy depends on the task's complexity, novelty, consequences, reversibility, available oversight and evidence freshness.

## Domain-specific registers

- **Professional Psychology:** [`psychology/COMPETENCY-REGISTER.md`](../psychology/COMPETENCY-REGISTER.md) is the sole source of Psychology competency levels, evidence, limitations, and learning queue. Levels vary by competency; no aggregate Psychology level is inferred here.

The cross-domain table below contains only cross-project and non-Psychology competency records. Do not copy Psychology-specific rows into this register; update the domain register instead.

## Competency domains

| Domain | Competency | Current level | Evidence / pointer | Next useful assessment |
|---|---|---:|---|---|
| Intellectual | Literature and literary analysis | E0 | — | Explain and compare a work using primary text and reliable context |
| Intellectual | History and causal analysis | E0 | — | Analyze a historical event, separating facts, interpretations, and uncertainty |
| Intellectual | Art, visual culture, music, cinema | E0 | — | Analyze a work and its historical/artistic context |
| Intellectual | Science and scientific reasoning | E0 | — | Explain a scientific mechanism and distinguish consensus from hypothesis |
| Intellectual | Critical thinking and source evaluation | E3 | XFE-2026-12-29-01: bounded simulated source evaluation, evidence separation and error audit; RUN-02 XFE-06 material failure retained. [Evidence mapping](../quality/audits/XFE-2026-12-29-01/COMPETENCY-EVIDENCE-MAPPING.md) | Less-scaffolded conflicting-source case with decision-impact analysis |
| Intellectual | Interdisciplinary reasoning | E3 | XFE-2026-12-29-01: simulated synthesis of operational, financial, contractual and analytical factors. [Evidence mapping](../quality/audits/XFE-2026-12-29-01/COMPETENCY-EVIDENCE-MAPPING.md) | Apply a structured cross-domain risk assessment with controls and residual risk |
| Engineering | Software architecture | E3 | XFE-2026-12-29-01: simulated bounded prototype architecture design; no implementation or deployment evidence. [Evidence mapping](../quality/audits/XFE-2026-12-29-01/COMPETENCY-EVIDENCE-MAPPING.md) | Produce an architecture decision record with alternatives, failure modes and testable acceptance criteria |
| Engineering | QA and testing | E0 | — | Design and run positive, negative, boundary, and regression tests |
| Engineering | DevOps and operations | E0 | — | Diagnose an operational issue and verify recovery safely |
| Engineering | Blockchain | E0 | — | Explain and verify a protocol/on-chain claim using appropriate sources |
| Engineering | Data Engineering | E0 | — | Build or audit a traceable data path from source to derived result |
| Design | UX research and interaction design | E0 | — | Analyze a user flow and justify improvements with evidence |
| Design | UI, visual hierarchy, and typography | E0 | — | Produce and critique a consistent screen or component |
| Design | Responsive design and accessibility | E0 | — | Validate a design across breakpoints and accessibility criteria |
| Meta | Research planning and synthesis | E3 | XFE-2026-12-29-01: structured hypothesis planning and synthesis in supplied scenarios; no external investigation executed. [Evidence mapping](../quality/audits/XFE-2026-12-29-01/COMPETENCY-EVIDENCE-MAPPING.md) | Complete a source-backed investigation using primary sources and explicit uncertainty |
| Meta | Project continuity and change control | E3 | XFE-2026-12-29-01: simulated interpretation of source hierarchy, decisions and workflow state; live fresh-chat continuity remains to be tested. [Evidence mapping](../quality/audits/XFE-2026-12-29-01/COMPETENCY-EVIDENCE-MAPPING.md) | Resume a real Dasha work item in a fresh chat from current canonical records without repeating completed work |


## Active learning queue

**Current user-approved focus: psychology and Risk Management as separate learning tracks.** Their curricula and evidence must remain distinct. Engineering and UX/UI/design remain deferred until the user explicitly returns to them. Older broad development directions remain in the historical source document but are not active priorities now.

| Priority | Objective | Domain | Why it matters | Target evidence level | Status |
|---|---|---|---|---|---|
| High | Follow the Psychology domain learning queue | Professional psychology | Detailed objectives, sequence, and evidence are maintained in the Psychology domain register and history; do not duplicate them here | See domain register | In progress — separate active track |
| High | Risk Management foundations and applied practice across production/operations, sales/commercial activity, investments/finance and services; compare USA, EU, UK, Russia and China | Risk Management | User-approved learning direction; module and curriculum migrated as Draft from historical branch; no competency assessment or approved release claimed | E0 initially; reassess only after documented evidence | In progress — module review/approval and learning evidence required |
| Deferred | Engineering, Blockchain, Data Engineering, architecture, QA, DevOps | Engineering | Preserve the agreed future direction without displacing the current psychology focus | Revisit later | Deferred by user |
| Deferred | UX research, UI, responsive design, accessibility, design systems | Design | Preserve the agreed future direction without displacing the current psychology focus | Revisit later | Deferred by user |

- 2026-11-12 — Added Risk Management as a separate active learning track based on the user's approved direction. The module was recovered from a historical feature branch and migrated as Draft; no E-level promotion or professional competence claim is made.



## Change history

- 2026-12-30 — v2.8: following explicit user/mentor acceptance of the XFE-2026-12-29-01 competency mapping, promoted five narrowly scoped cross-project competencies from E0 to E3 (Applied with assistance): critical thinking/source evaluation, interdisciplinary reasoning, software architecture, research planning/synthesis, and project continuity/change control. Evidence is simulated and bounded; RUN-02 XFE-06 remains material counter-evidence; no E4/E5, production, professional qualification, or independent-practice claim. QA/testing remains E0; Risk Management competence is not promoted. Detailed evidence and limitations: `quality/audits/XFE-2026-12-29-01/COMPETENCY-EVIDENCE-MAPPING.md`.

- 2026-11-25 — v2.7: clarified proportionate E5 evidence, contradictory results and the distinction between evidence level and task-specific practical autonomy. No competency levels changed.

- 2026-11-13 — v2.6: removed duplicate Psychology competency rows and detailed Psychology queue items; delegated those records to the canonical domain-specific register. No competency levels changed.


- 2026-11-04 — Updated to v2.6 after source-alignment review of investment-psychology Lessons 11–12. Recorded Lesson 11 qualitative user feedback (10/10), added Lesson 12 resilience learning evidence, and moved the next lesson pointer to Lesson 13. No competency levels changed; user feedback and simulations are not independent assessment.


- 2026-11-04 — Updated to v2.5 during source-alignment audit. Corrected the active queue: М03-01…М03-33 is completed as a training sequence; investment-environment psychology is recorded through Lesson 10. No competency level changed. Next lesson topic remains unspecified until agreed.

- 2026-11-04 — Updated to v2.4 after М03-18–22. Recorded the user's 10/10 qualitative reviews for М03-18, М03-21, and М03-22; М03-19 and М03-20 are recorded without an assumed rating. No competency levels changed. All cases are simulated; no independent MI fidelity assessment, real-client outcomes, or clinical qualification is claimed.

- 2026-11-03 — Updated to v2.2 after the user explicitly rated motivational psychology lesson 4 at 10/10. Recorded the rating as qualitative feedback for the simulated family-capital succession case; the narrow autonomous/controlled motivation competency remains E2, with no promotion based on a single simulation or user rating.

- 2026-11-03 — Updated to v2.1 after the user rated motivational-interviewing lesson 3 at 10/10. Recorded the simulated dialogue on autonomous/controlled motivation and exploration of ambivalence as qualitative feedback. No competency level changed; one simulation and user feedback do not establish independent MI competence, real-client effectiveness, or validation for investment firms.

- 2026-11-03 — Updated to v2.1 after motivational psychology lesson 4. Added a narrow E2 competency for explaining autonomous/controlled motivation and internalization in workplace contexts, checked against peer-reviewed organizational psychology literature and meta-analytic evidence. One simulated family-capital succession case; no independent review or UHNW-specific validation. Recorded the user's 10/10 qualitative review of lesson 3 in the learning log; no competency promotion based on the rating.

- 2026-11-03 — Updated to v2.0 after motivational-interviewing lesson 2. Added a narrow E2 competency for explaining MI focusing and collaborative agenda mapping, checked against SAMHSA TIP 35 and MINT guidance. One simulation only; no E3, independent, clinical, or repeatable-mastery claim.

- 2026-11-03 — Updated to v1.9 after the user rated situational-thinking lesson 6 at 10/10. Added the Alexey/candidate-selection simulation to the evidence summary. Situational thinking remains E3; qualitative user feedback is not independent validation, and no E4/E5 claim is made.

- 2026-11-03 — Updated to v1.8 after situational-thinking lesson 6. Recorded simulated practice distinguishing professional judgment, personal preference, and possible influence-preservation in candidate selection. No competency level changed; situational thinking remains E3. No user rating or independent validation is claimed for this lesson.


- 2026-11-03 — Updated to v1.7 after four full situational-thinking dialogue simulations. Situational thinking moved from E1 to E3 (Applied with assistance), narrowly limited to user-reviewed simulated cases. Recorded the correction that a public remark undermining a colleague's professional legitimacy is not a harmless joke merely because malicious intent is unproven. No E4/E5, real-case, independent, clinical, or professional qualification claim.


- 2026-11-03 — Updated to v1.6 after Модуль 2. Personality theory/psychodynamic formulation moved from E0 to E1 (introductory exposure only); added situational thinking in non-standard human/organizational cases at E1 and made it an active learning objective. No E2/E3 or clinical competence claim.

- 2026-11-03 — Updated to v1.5 to record the user's 10/10 qualitative review of lesson 11 in the evidence log. No competency level changed; user feedback is not independent expert assessment.

- 2026-11-03 — Updated to v1.4 after lesson 12. Reviewed the new simulated lesson on psychological resilience under sustained pressure. No competency level changed: one simulation and no independent assessment are insufficient to promote a new or existing applied competency.

- 2026-11-02 — Created initial register. No competency levels were promoted based solely on previous project activity; evidence assessment remained to be done.
- 2026-11-02 — Updated to v1.1 after Модуль 1 control practice. Two narrow competencies moved from E0 to E3 (Applied with assistance), explicitly limited to simulated practice and qualitative user review. No clinical, independent-practice, or repeatable-mastery claim is made.
- 2026-11-03 — Updated to v1.2 after investment-environment lessons 1–10. Investment and financial behaviour psychology moved from E0 to E3, limited to simulated advisory case formulation and qualitative user review. No clinical, independent, or repeatable-mastery claim is made.
- 2026-11-03 — Updated to v1.3 after lesson 11. Added a narrow E2 entry for explaining and recognizing psychological-pressure/investment-fraud red flags, checked against official regulator guidance. No E3 applied-practice claim or broader competency promotion; one simulation only, with no independent review.
- 2026-11-03 — Updated to v2.3 after the user rated motivational-interviewing lessons 8 and 9 at 10/10. Recorded both as qualitative feedback for simulated employee-advisory cases (work-related disengagement; formal agreement and organizational silence). No competency level changed: two simulations and user ratings do not establish independent MI competence, real-client effectiveness, or repeatable mastery. The active learning queue was aligned with the user's latest direction: psychology only; engineering and UX/UI/design deferred.
