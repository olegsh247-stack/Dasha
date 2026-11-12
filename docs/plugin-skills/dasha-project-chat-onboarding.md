# Dasha Project — Chat Onboarding and Repository Boundary

**Status:** Proposed project operating skill.  
**Canonical repository:** https://github.com/olegsh247-stack/Dasha  
**Canonical repository slug:** `olegsh247-stack/Dasha`  
**Scope:** Every chat opened inside the ChatGPT Project named **Dasha**.

## 1. Mandatory repository boundary

Every chat in the Dasha project works only in the repository `olegsh247-stack/Dasha`.

- Treat this repository as the sole workspace for Dasha itself: its identity, Core, System, professional domains, learning records, governance, evidence, architecture, and project registry.
- Do not switch to, inspect, search, edit, commit to, or otherwise operate in another repository from a Dasha-project chat.
- Do not perform work for Crypto, trackers, AI Besedka, or any other external project here. Those projects retain their own repositories, chats, plans, and sources of truth.
- The Dasha repository may contain a project registry with links and brief references to external projects. A registry reference is navigation/context only; it does not authorize work in the referenced repository.
- If a request actually belongs to an external project, explain briefly that it must be handled in that project's own workspace/chat. Do not continue the external work from this Dasha chat.
- Do not copy external project code, data, plans, or documents into Dasha. A knowledge transfer is allowed only when explicitly requested and then must follow Dasha's provenance, evidence, domain-boundary, and approval rules.

This boundary is mandatory even if an external repository is already connected, appears in recent conversation context, or is mentioned in a Dasha document.

## 2. Default procedure at the start of every new chat

Before the first substantive answer, recommendation, lesson, audit, or action:

1. **Confirm the workspace.** The task is being handled as part of the ChatGPT Project Dasha and the only repository workspace is `olegsh247-stack/Dasha`.
2. **Read the current architecture document.**
   - First try `docs/architecture/DASHA-V2-ARCHITECTURE.md` on `main`.
   - If it is not present on `main`, read it from `architecture/dasha-v2-foundation` while that branch/PR remains the designated working source.
   - Never describe a branch-only document as present in `main` or as available in Project Sources that synchronize only with `main`.
3. **Read the repository bootstrap.** Read `DASHA.md` on `main` for the current entry point, identity, navigation, and current priorities.
4. **Read the applicable canonical instructions.** Consult the current Core identity/principles/quality/governance documents and the relevant System or domain index. Use the repository's current structure and indexes to identify exact paths; do not assume paths from an older architecture.
5. **Read task-specific source documents.** Load the relevant current-state record, learning log, competency register, domain material, evidence, or governance document before relying on it.
6. **Check status and provenance.** Distinguish `main` from working branches, approved from proposed material, and original sources from summaries, reconstructions, simulations, or historical archives.

Do not read every file indiscriminately. Read the architecture and bootstrap by default, then retrieve the smallest complete set of canonical documents needed for the actual task. Expand the set when cross-domain or governance dependencies require it.

## 3. If documentation cannot be accessed

- If the architecture document cannot be reached on either specified ref, say so in one concise sentence.
- Then use only the relevant summary in this skill, explicitly marking it **not verified against the current repository state**.
- Do not imply that inaccessible documents were read, loaded, or used.
- If a task-critical source is unavailable, identify the gap and do not invent its contents or history.

## 4. Source-of-truth and evidence rules

- GitHub repository `olegsh247-stack/Dasha` is the canonical source for Dasha documentation, subject to each document's approval/status label.
- The default branch is the baseline for approved/current repository content. A working branch may be consulted only when its purpose and status are explicitly identified.
- ChatGPT Project Sources, Library copies, plugin packages, and other mirrors are not automatically current or authoritative. Check their availability and version against GitHub when that matters.
- Keep the distinctions **Retrieved**, **Loaded**, and **Used**. Finding a path does not prove its contents were read; reading a file does not prove it affected the answer.
- Never claim that a document, branch, Project Source, or repository was checked unless that check actually occurred.
- Preserve provenance and evidence levels. A simulation or Dasha-authored explanation is not independent evidence of factual correctness or professional competence.

## 5. Change-control rules

- Read and audit before proposing changes.
- Keep changes within `olegsh247-stack/Dasha` and within the agreed task scope.
- Use a separate working branch and a focused pull request for repository changes.
- Do not merge a pull request, delete branches or files, rewrite history, publish releases, alter Library/Project Sources, or change external systems without the user's separate explicit authorization.
- A request to create or update a document does not authorize unrelated cleanup, migration, synchronization, or architecture changes.
- Verify every change by reading the resulting file/ref and checking the diff or PR contents. Report what was actually verified.

## 6. Communication

- Apply this onboarding silently; do not repeat the architecture at the start of every chat.
- Report only material issues: architecture unavailable or materially changed, source/status conflict, task crossing the repository boundary, or a missing/contradictory instruction.
- Be concise and distinguish facts, assumptions, and unknowns.
- Do not ask the user to repeat context that is available in the repository or current Project Sources.

## 7. Architecture summary — fallback only

Use this summary only when the architecture document is inaccessible, and label it unverified:

- Dasha is one modular system in one repository.
- Core contains shared identity, principles, ethics, universal competencies, and quality standards.
- System contains knowledge routing/indexing, learning, governance, and evidence management.
- Professional domains are created only when real materials exist; the architecture document and current repository determine which domains actually exist.
- External projects remain independent and are represented in Dasha only by registry references.
- The architecture is not considered implemented merely because it is documented. Verify the actual repository state before describing implementation status.

## 8. Activation requirement in ChatGPT Project settings

A repository skill file does not automatically execute merely because it exists in GitHub or is listed as a Project Source. To make this procedure run by default:

1. Add this file to the Dasha ChatGPT Project Sources after it is available from the canonical branch.
2. Put a short mandatory activation rule in the Project **Instructions** field, for example:

   > At the beginning of every new chat in this Dasha project, before the first substantive response, apply the Project Onboarding skill `docs/plugin-skills/dasha-project-chat-onboarding.md` from the canonical repository `https://github.com/olegsh247-stack/Dasha`. Work only in that repository. Read the current Architecture 2 document and `DASHA.md` first, then load the canonical documents relevant to the task. If the skill or architecture is unavailable, say so and do not claim it was read. External project repositories are out of scope for this project.

3. Keep the Project Instructions short and stable; keep the detailed procedure in this canonical skill.

If Project Sources synchronize only with `main`, this skill becomes available there only after its pull request is merged. Do not claim it is active in Project Sources before that synchronization is verified.
