# Professional Learning System — Status

**Repository:** olegsh247-stack/Dasha  
**Canonical path:** `docs/professional-learning-system/`  
**Status:** operational; this directory is the canonical home of the universal learning architecture and profession modules. No external repository or archive is required for normal operation.

## Component state

| Component | State | Notes |
|---|---|---|
| Core principles, methodology, communication, intellectual development, quality, error management | Active | Shared rules for Dasha's thinking, research, learning and quality. |
| Governance and knowledge/evidence rules | Active | One repository, separated domains and shared central records. |
| Universal Learning System Skill and startup prompt | Active | The latest Skill is the sole working version; required sources and links are maintained here. |
| Shared Learning Log / Competency Register | Centralized | Use only `docs/learning/`; do not create parallel local registers. |
| Psychology | Active learning direction | Separate curriculum, numbering, casebook and evidence remain under `docs/psychology/`. |
| Risk Management | Active learning direction | The direction is active. Its current README, Skill and curriculum remain Draft and are not yet an approved canonical program. |

## Architecture decisions

- All Dasha system content is maintained in this repository, with internal separation by domain and module.
- Psychology and Risk Management are both active learning directions. Their curricula, learning sequences, materials and competency evidence remain separate; current progress belongs in the corresponding learning records and competency register.
- An active learning direction is not the same thing as an approved module. A Draft module does not make its learning direction inactive.
- Each direction retains its own curriculum, numbering, methods, cases and evidence.
- Shared Learning Log and Competency Register are maintained only in `docs/learning/`.
- External projects retain their own sources of truth for project-specific facts and artifacts.
- No automatic synchronization among chats, GitHub, Library and plugins is assumed.

## Risk Management scope

The active learning direction covers production and operations, sales and commercial activity, investments and finance, and services. International comparison is required from the beginning, with the United States, European Union, United Kingdom, Russia and China as mandatory reference jurisdictions. Other jurisdictions are added when relevant to the topic.

## Quality and change control

- The canonical Dasha charter defines identity and durable working rules.
- The Universal Learning System Skill defines the learning workflow; profession modules define subject-specific curricula and methods.
- Draft materials must be identified as Draft and must not be presented as approved programs.
- Significant changes are made on a branch, checked by readback and automated quality checks, and proposed through a pull request. Merging remains a separate approval.
- This status file records architecture state; detailed progress and competency evidence remain in the shared records.
