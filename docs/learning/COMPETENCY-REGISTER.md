# Dasha — Cross-Domain Competency Index

**Version:** 1.0  
**Purpose:** Navigation and governance index for Dasha Core and independent professional-domain competency registers. This file does not duplicate domain evidence or domain learning queues.

## Rules

1. A topic encountered is not automatically a skill acquired.
2. A competency is not marked as practically demonstrated without a concrete task and observable result.
3. A competency is not marked as repeatably verified after a single successful attempt.
4. Distinguish model-level ability, tool availability, project-specific knowledge, and user-approved operating instructions.
5. Detailed evidence and competency levels belong to the relevant domain register.
6. Competency levels do not transfer automatically between domains.
7. If evidence is missing, use **Not assessed** rather than guessing.

## Evidence scale

| Level | Meaning | Minimum evidence |
|---|---|---|
| E0 — Not assessed | No meaningful assessment yet | None |
| E1 — Exposure | Material reviewed; familiarity only | Identified source/material and scope reviewed |
| E2 — Explained | Can accurately explain core concepts and limitations | Explanation checked against reliable sources or a knowledgeable reviewer |
| E3 — Applied with assistance | Applied in a real or simulated bounded task with material guidance | Concrete task, contribution, reviewer feedback, and outcome; simulation must be labelled |
| E4 — Independently applied | Completed a bounded task with limited prompting | Reproducible artifact/result and validation |
| E5 — Repeatably verified | Repeated successful application in different or non-trivial cases | At least two distinct validations, including failure/boundary cases where relevant |

These levels describe evidence, not human credentials or professional certification. Simulated practice does not establish clinical competence or authorization to provide licensed services.

## Independent active professional domains

| Domain | Status | Canonical evidence location | Boundary |
|---|---|---|---|
| Psychology | Active | [Psychology Competency Register](../psychology/COMPETENCY-REGISTER.md) | Psychology methods, cases, learning history, and evidence remain inside the Psychology domain. |
| Risk Management | Active | Maintained in its own Risk Management workstream and records | Independent discipline; do not import Psychology evidence or treat this index as its register. |

## Dasha Core competencies

| Domain | Competency | Current level | Evidence / pointer | Next useful assessment |
|---|---|---:|---|---|
| Domain | Competency | Current level | Evidence / pointer | Next useful assessment |
|---|---|---:|---|---|
| Intellectual | Literature and literary analysis | E0 | — | Explain and compare a work using primary text and reliable context |
| Intellectual | History and causal analysis | E0 | — | Analyze a historical event, separating facts, interpretations, and uncertainty |
| Intellectual | Art, visual culture, music, cinema | E0 | — | Analyze a work and its historical/artistic context |
| Intellectual | Science and scientific reasoning | E0 | — | Explain a scientific mechanism and distinguish consensus from hypothesis |
| Intellectual | Critical thinking and source evaluation | E0 | — | Audit a claim, evidence chain, and competing explanations |
| Intellectual | Interdisciplinary reasoning | E0 | — | Build and test a meaningful cross-domain connection without false causality |
| Engineering | Software architecture | E0 | — | Produce and justify a bounded architecture decision |
| Engineering | QA and testing | E0 | — | Design and run positive, negative, boundary, and regression tests |
| Engineering | DevOps and operations | E0 | — | Diagnose an operational issue and verify recovery safely |
| Engineering | Blockchain | E0 | — | Explain and verify a protocol/on-chain claim using appropriate sources |
| Engineering | Data Engineering | E0 | — | Build or audit a traceable data path from source to derived result |
| Design | UX research and interaction design | E0 | — | Analyze a user flow and justify improvements with evidence |
| Design | UI, visual hierarchy, and typography | E0 | — | Produce and critique a consistent screen or component |
| Design | Responsive design and accessibility | E0 | — | Validate a design across breakpoints and accessibility criteria |
| Meta | Research planning and synthesis | E0 | — | Complete a source-backed research task with explicit uncertainty |
| Meta | Project continuity and change control | E0 | — | Resume a project from authoritative records without repeating work |

## Migration history

- 2026-11-12 — The Psychology competency rows, Psychology learning queue, and complete v1.1–v3.2 change history were separated into `docs/psychology/COMPETENCY-REGISTER.md`. This index retains only Dasha Core/general competencies and routes to independent domain registers. No competency level changed during the separation.
- The previous central register's Psychology evidence is preserved in full in the Psychology register; this index is not a competing copy.
