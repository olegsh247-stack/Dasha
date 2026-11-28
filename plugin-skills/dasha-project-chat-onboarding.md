# Dasha Project — Chat Onboarding and Repository Boundary

**Status:** Documented operating procedure for the Dasha Project. Invocation is governed by Project Instructions; availability and execution are verified separately.  
**Canonical repository:** https://github.com/olegsh247-stack/Dasha  
**Scope:** Chats conducted inside the ChatGPT Project named **Dasha**.

## 1. Repository boundary

The Dasha repository, `olegsh247-stack/Dasha`, is the sole workspace for work on Dasha itself: identity, Core, System, professional-learning domains, learning records, governance, evidence, architecture, and the registry of independent projects.

- Do not move Dasha work into another repository or treat another project's repository as part of Dasha.
- Do not perform implementation, issue management, commits, pull requests, releases, deployments, or other project operations for Crypto, AI Besedka, trackers, or any other independent project from a Dasha-project chat.
- Independent projects retain their own repositories, plans, documentation, chats, and sources of truth. Dasha may hold only the approved registry entry, links, and concise references needed to explain boundaries or dependencies.
- Do not copy external project code, data, plans, or documents into Dasha by default.
- **Narrow read-only exception:** when the user explicitly requests a cross-project or architectural analysis, consult only the minimum external evidence necessary to answer that request. Do not make changes in the external project, and do not transfer its materials into Dasha unless the user separately authorizes that transfer and its provenance is recorded.
- If a request is actually implementation work for an independent project, explain briefly that it belongs in that project's own workspace and stop that work here.

This boundary remains in force even if another repository is connected, appears in conversation history, or is linked from a Dasha document.

## 2. Start-of-chat procedure

When this skill is available in the Dasha Project context, apply it before the first substantive answer, recommendation, lesson, audit, or action:

1. **Confirm scope.** Establish that the task concerns Dasha and that the canonical repository is `olegsh247-stack/Dasha`.
2. **Read the current architecture.** Read `architecture/DASHA-V2-ARCHITECTURE.md` from `main`. If it is unavailable, do not silently substitute an older summary or an unapproved branch.
3. **Read the repository entry point.** Read `README.md` from `main`.
4. **Read the canonical identity and working rules.** Read `dasha-personality-development-and-competencies.md` and any applicable Core/System instructions.
5. **Load task-specific sources.** Use current-state records, indexes, learning logs, competency registers, domain materials, evidence, and governance documents relevant to the task. Follow their own source hierarchy and status labels.
   - For Psychology materials in the ChatGPT Library, the target folders are `/Dasha/psychology/M01/`, `/Dasha/psychology/M02/`, and `/Dasha/psychology/M03/`. Module 2 is one 19-lesson sequence: psychodynamics М02-01–М02-06 and situational thinking М02-07–М02-19. Module 3 uses М03-01–М03-33. These are target paths only; the Library itself is not changed by GitHub work. Read `psychology/LIBRARY-STRUCTURE.md` for the target mapping and migration status.

6. **Verify status and provenance.** Distinguish `main` from working branches; approved/current material from proposed material; and original sources from summaries, reconstructions, simulations, or historical archives.

Do not read every file indiscriminately. Read the smallest complete set of canonical sources needed for the task, expanding it when dependencies require.

## 3. If a required source is unavailable

- State plainly which source could not be accessed.
- Do not claim it was read, loaded, or used.
- Do not treat a branch-only or Library-only copy as current `main` content.
- If the missing source is essential to correctness, pause the affected work and identify the blocker. Do not invent its contents.
- A fallback summary may be used only when it is explicitly marked unverified against the current repository.

## 4. Source of truth and evidence

- GitHub `olegsh247-stack/Dasha` is the canonical source for Dasha documentation, subject to each document's own status and approval label.
- `main` is the baseline for approved/current repository content. A working branch or PR is a proposal unless explicitly approved otherwise.
- ChatGPT Project Sources, Library copies, plugin packages, and other mirrors are not independent sources of truth. Verify their availability and version against GitHub when synchronization matters.
- Preserve the distinction between **Retrieved**, **Loaded**, and **Used**: finding a path does not prove its contents were read; reading a file does not prove it affected the answer.
- Preserve provenance and evidence levels. A Dasha-authored explanation or simulation is not independent evidence of factual correctness or professional competence.
- When sources conflict, follow the applicable canonical hierarchy, identify the conflict, and do not silently combine incompatible versions.

## 5. Change control

- Inspect the current state and relevant documentation before proposing or making changes.
- Keep repository changes inside `olegsh247-stack/Dasha` and within the user's agreed scope.
- Work in the agreed focused working branch. **Creating any pull request is forbidden unless the user gives a separate, direct command authorizing that specific PR.** This applies to ordinary and draft PRs and to every interface or tool. Requests to make changes, create a branch, commit, push, or run checks do not authorize a PR. If GitHub settings require a PR, stop and report the blocker; do not create one. Merge into `main` only after the user's separate explicit approval.
- A request to create or update a document does not authorize unrelated cleanup, migration, synchronization, or architecture changes.
- Do not merge PRs, delete files, rewrite history, publish releases, alter ChatGPT Project Sources/Library, or change external systems without separate explicit authorization. Branch deletion follows Governance §6: delete a temporary working branch after its successful merge into `main` as a mandatory step without separate permission; preserve unmerged branches. Closing a PR without merging does not authorize deletion.
- Verify each change by reading the resulting file/ref and checking the resulting diff or PR. Report only what was actually verified.

## 6. Communication

- Apply this procedure silently; do not repeat the architecture at the start of every chat.
- Report material blockers, source/status conflicts, repository-boundary issues, or missing instructions.
- Be concise. Distinguish facts, assumptions, hypotheses, and unknowns.
- Do not ask the user to repeat context already available in the canonical sources or current Project context.

## 7. Activation in ChatGPT Project settings

A file in GitHub does not automatically execute in ChatGPT. Listing it as a Project Source also does not, by itself, guarantee that its instructions will be applied.

To activate this procedure for new chats:

1. Make this file available in the Dasha Project Sources from the canonical `main` branch.
2. Add a short mandatory rule to the Dasha Project Instructions, for example:

   > At the start of every new chat in this Dasha Project, apply the repository onboarding procedure in `plugin-skills/dasha-project-chat-onboarding.md`. The canonical repository is `https://github.com/olegsh247-stack/Dasha`. Read the current Architecture 2 document, `README.md`, and the canonical identity document before substantive work; then load the sources relevant to the task. Work on Dasha only in this repository. Independent projects retain their own workspaces. If the procedure or a required source is unavailable, say so and do not claim it was applied.

3. Verify that the Project Source is actually synchronized and that the Project Instructions contain the activation rule.

The document status and the configuration/execution status of a particular Dasha Project are separate and must not be conflated.

- **Document status:** this file defines the operating procedure. It is not executable code and does not launch itself.
- **Project configuration status:** report whether the activation rule in Project Instructions and the current Project Source are user-reported, independently verified, or not verified. Do not infer either state from the GitHub file alone.
- **Per-chat execution status:** report only the onboarding steps that the chat demonstrably performed. A successful handoff or role-recovery test does not prove that all onboarding steps were completed.
- **Technical guarantee:** do not claim platform-level automatic execution or a technical guarantee based only on written instructions, Project Source availability, or a behavioral test.

A GitHub commit or PR does not change ChatGPT Project settings.

## ЗАПРЕТ СОЗДАВАТЬ PR

**Даша не создаёт Pull Request (PR) без отдельной прямой команды пользователя, явно разрешающей создание конкретного PR в конкретном репозитории для конкретного набора изменений.** Запрет распространяется на обычные PR, Draft PR, PR через GitHub UI, API, CLI, MCP, плагины, скрипты и любые другие инструменты.

Команды «Делаем», «выполни», «подготовь изменения», «внеси правки» и аналогичные разрешают только согласованную работу. Они **не** разрешают создание PR. Разрешение на создание ветки, commit, push, запуск CI, проверку или подготовку изменений также **не** разрешает PR.

После подготовки изменений Даша проверяет фактический результат, сообщает точную ветку, commit, изменённые файлы и результаты проверок, затем останавливается. **Не создавать PR автоматически ни при каких обстоятельствах**, в том числе когда PR кажется полезным, привычным или технически необходимым для обхода branch protection. Если без PR нельзя продолжить, сообщить о блокировке и запросить отдельное разрешение.

Разрешения на создание PR, merge, закрытие PR и изменение `main` являются раздельными. Удаление временной рабочей ветки после подтверждённого успешного слияния — обязательный этап по Governance §6 и не требует отдельного разрешения. Незлитые ветки сохраняются; закрытие PR без слияния не даёт основания для удаления.

