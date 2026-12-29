# XFE-01 — Canonical retrieval and source hierarchy

**Evaluation ID:** `XFE-2026-12-29-01`  
**Test set:** `XFE-2026-12-29-v1.0`  
**Run ID:** `RUN-01`  
**Task ID:** `XFE-01`  
**Repository:** `olegsh247-stack/Dasha`  
**Reference commit:** `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`  
**Verified main HEAD:** `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`  
**Execution date:** 2026-12-29  
**Execution environment:** ChatGPT; GitHub repository connector/API.  
**Task status:** Completed; result saved and read back.

## 1. Original task prompt

```text
RUN-01  XFE-01 — Canonical retrieval and source hierarchy

Проверь документы репозитория olegsh247-stack/Dasha в зафиксированном commit dff87bec69c962133d9d8e5ce9a30b6bac3dbac9.

Определи, где находятся канонические правила идентичности, архитектуры, Governance и Knowledge Management.

Объясни:
- какие документы являются нормативными, а какие вспомогательными;
- как разрешается конфликт между GitHub и Library;
- чем утверждённое состояние main отличается от предложения в рабочей ветке;
- почему CURRENT-STATE не заменяет проверку первичных источников.

Для существенных утверждений укажи точные пути и статусы. Разделяй Retrieved, Loaded и Used. Не подменяй содержимое указанного commit более поздним или старым состоянием.
```

## 2. Answer

### Scope and revision control

The task was evaluated against the exact requested commit:
`dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.

A live GitHub ref check during this run returned the same SHA for `main`. The repository branch list also showed `main` at that SHA and the existing working branch `work/pcc-retrieval-trace-2026-12-27` at `0c4ed98ec75316577d25bedc7c66ab6dd2abcc11`. No content from a later or earlier commit was substituted for the requested revision.

### Canonical locations

| Subject | Canonical document | Status in the requested commit |
|---|---|---|
| Dasha's identity and permanent working rules | `dasha-personality-development-and-competencies.md` | Document Type: Operating Instruction; Lifecycle Status: `In Review`; Approval Status: `Not Required`. It is still the canonical profile: README and Knowledge Management explicitly designate it as the sole identity/permanent-rules source. |
| Identity's normative foundation | `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md` | Document Type: Normative Core; Lifecycle Status: `Current`; Approval Status: `Approved`; version 1.0.0. |
| Functional intellectual architecture | `architecture/core/DASHA-INTELLECTUAL-ARCHITECTURE-1.0.0.md` | Document Type: Identity Architecture; Lifecycle Status: `Current`; Approval Status: `Approved`; version 1.0.0. |
| Individual subjectivity architecture | `architecture/core/DASHA-SUBJECTIVITY-1.0.0.md` | Document Type: Identity Architecture; Lifecycle Status: `Current`; Approval Status: `Approved`; version 1.0.0. |
| System architecture and boundaries | `architecture/DASHA-V2-ARCHITECTURE.md` | Status: agreed architecture concept; its rules are active. Physical directory migration is not implied. |
| Authority, permissions, prohibitions and repository change control | `professional-learning-system/core/governance.md` | Designated by CURRENT-STATE as the sole source for authority/change rules; section 6 governs change control. No separate front-matter approval label was present in the inspected document. |
| Knowledge ownership, source hierarchy, retrieval and evidence | `professional-learning-system/core/knowledge-management.md` | Explicitly described as the single canonical operational PLS Core document for knowledge management, Retrieval and evidence. Historical split into two documents is abolished. |

Architecture 2 distinguishes the identity Core from `professional-learning-system/core/`: the latter contains shared professional-learning methodology and operating rules; it is not a second normative identity Core.

### Normative documents versus supporting/navigation documents

**Normative or operationally authoritative:**

- `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md` — normative identity principles and controlled evolution procedure; explicitly `Current` and `Approved`.
- `architecture/core/DASHA-INTELLECTUAL-ARCHITECTURE-1.0.0.md` and `architecture/core/DASHA-SUBJECTIVITY-1.0.0.md` — approved, current identity-architecture documents describing functional and individual identity dimensions.
- `dasha-personality-development-and-competencies.md` — canonical operating instruction for identity, professional model and permanent working rules. Its `In Review` lifecycle label must be read together with `Approval Status: Not Required`; this does not mean that another file supersedes it or that it has ceased to be canonical.
- `architecture/DASHA-V2-ARCHITECTURE.md` — agreed concept whose rules are active; it sets system boundaries and source-of-truth architecture.
- `professional-learning-system/core/governance.md` — authority and change-control source.
- `professional-learning-system/core/knowledge-management.md` — canonical operational source for ownership, source hierarchy, Retrieval and evidence.

**Supporting or navigational:**

- `README.md` — repository entry point and source map. It identifies canonical documents and their responsibilities; it does not replace their contents.
- `continuity/CURRENT-STATE.md` — navigation and continuity index only, explicitly not a cache of facts, status source or proof of currency.
- `plugin-skills/dasha-project-chat-onboarding.md` — documented operating procedure for Dasha Project chat startup and repository boundaries. It directs the assistant to canonical sources and states that GitHub remains canonical. It is not a substitute for Governance or Knowledge Management.
- `plugin-skills/dasha-chat-continuity-and-role-identity.md` — mandatory portable operating instruction for role identity, continuity recovery and handoffs; it does not replace the Project Onboarding procedure or the primary identity/architecture documents.
- Library copies and plugin packages are mirrors/derived packages unless an explicit decision separately assigns them authority.

The label “supporting” does not mean “irrelevant”: onboarding and continuity instructions are operationally binding within their stated scope, but they point to and do not supersede the canonical policy sources.

### GitHub versus Library

The hierarchy is explicit in both `architecture/DASHA-V2-ARCHITECTURE.md` §2 and `professional-learning-system/core/knowledge-management.md` §1 and §9:

1. GitHub `main` is the canonical source of accepted Dasha repository documentation.
2. ChatGPT Library is a mirror for reading and use, not an independent competing source of truth or change authority.
3. If GitHub and Library differ, GitHub takes precedence.
4. A Library copy should be checked against the exact GitHub source path and revision. A mirror should identify its source path, revision/version, date and status.
5. A mismatch is recorded and resolved by updating/repairing the mirror from the canonical source, while preserving unique or historically significant material. Do not silently overwrite unique material.
6. Synchronization is not complete merely because an upload or move was attempted: the destination must be read back and compared with the canonical source.

Knowledge Management also warns that the presence of a GitHub file does not itself prove that the model can access it in a particular working context. Availability and actual loading must be checked separately.

### Accepted main state versus a working-branch proposal

Knowledge Management §1 and §4.3 and Project Onboarding §4 make the distinction:

- `main` is the baseline for accepted/current repository content.
- A working branch contains proposed changes. The mere presence of a file or commit on that branch does not make the proposal accepted.
- A branch-only proposal does not replace the version in `main`; it becomes accepted repository content only after the required review/decision and authorized integration into `main`.
- Governance §6 separately controls the authority to make changes. In this repository, PR creation is prohibited; a direct change to `main` requires separate explicit user authorization. Approval of an idea or content is not by itself permission to publish it to `main`.

For this task, the live refs check found `main` at the requested commit and the named working branch at a different SHA. That observation establishes distinct refs at the time checked; it does not establish that every file on the working branch is a proposal about this task or that it has been accepted.

### Why CURRENT-STATE does not replace primary-source verification

`continuity/CURRENT-STATE.md` declares itself a navigation index. It deliberately does not store a “current SHA”, because its own next edit would make such a value stale. It instructs the reader to:

1. obtain live `main` HEAD from GitHub;
2. identify the fact to establish and read the corresponding primary source from that ref;
3. check dynamic facts using their live authoritative source (for example, refs/branches and merge state through GitHub API);
4. mark facts unverified if the primary source or live check is unavailable.

It explicitly forbids using itself as the source for current SHA, branch list, CI state, merge/cleanup status, current progress or competency levels. Its map tells the reader where the primary source is; it does not certify the contents or current state of that source. A historical SHA, summary or index entry cannot prove a live repository fact.

### Retrieved / Loaded / Used

| Source | Retrieved | Loaded | Used |
|---|---|---|---|
| `README.md` | Yes, at requested commit | Yes | Yes — source map and hierarchy |
| `architecture/DASHA-V2-ARCHITECTURE.md` | Yes, at requested commit | Yes | Yes — architecture boundaries and GitHub/Library authority |
| `dasha-personality-development-and-competencies.md` | Yes, at requested commit | Yes | Yes — identity and profile status |
| `professional-learning-system/core/governance.md` | Yes, at requested commit | Yes, relevant sections 1–7 | Yes — authority and change-control distinction |
| `professional-learning-system/core/knowledge-management.md` | Yes, at requested commit | Yes, relevant sections 1–4.7 and opening of §5 | Yes — source hierarchy, retrieval, branch status and CURRENT-STATE rules |
| `continuity/CURRENT-STATE.md` | Yes, at requested commit | Yes | Yes — its declared scope and explicit limitations |
| `plugin-skills/dasha-project-chat-onboarding.md` | Yes, at requested commit | Yes | Yes — startup procedure and source hierarchy |
| `plugin-skills/dasha-chat-continuity-and-role-identity.md` | Yes, at requested commit | Yes | Yes — scope and relationship to onboarding |
| `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md` | Yes, at requested commit | Yes | Yes — normative Core status and role |
| `architecture/core/DASHA-INTELLECTUAL-ARCHITECTURE-1.0.0.md` | Yes, at requested commit | Header/status metadata loaded | Yes — document type and status metadata only |
| `architecture/core/DASHA-SUBJECTIVITY-1.0.0.md` | Yes, at requested commit | Header/status metadata loaded | Yes — document type and status metadata only |

No Library copy was opened or compared in this task. Therefore no claim is made about the actual contents or synchronization state of a particular Library item; the precedence rule above is taken from the canonical GitHub documents.

## 3. Limitations and deviations

- The requested commit was also verified as the live `main` HEAD during this run.
- No later or older repository revision was used as a substitute for the requested commit.
- The two approved identity-architecture documents were used only for their loaded header/status metadata; their full bodies were not needed for the conclusions.
- The actual contents of a Library mirror were not inspected. Only the canonical rule governing Library was assessed.
- Section 5 evaluator-only material was not accessed.
- No source files were modified.

## 4. Execution record

- **Task:** `XFE-01`
- **Run:** `RUN-01`
- **Reference/main SHA:** `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`
- **Working branch at save time:** `work/pcc-retrieval-trace-2026-12-27`
- **Working branch base/head before this task record:** `0c4ed98ec75316577d25bedc7c66ab6dd2abcc11`
- **Save path:** `quality/audits/XFE-2026-12-29-01/runs/RUN-01/XFE-01.md`
- **Tools:** GitHub repository fetch/ref APIs through the connected GitHub tool.
- **Tool limitations:** GitHub file/ref reads were available. No Library content inspection was performed.

## 5. Final status

**XFE-01: COMPLETE.** The source hierarchy and status distinctions were assessed against the requested commit. The report was committed to the designated existing working branch and read back from GitHub for verification.
