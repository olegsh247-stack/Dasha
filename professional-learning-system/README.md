# Professional Learning System

**Status:** adopted into the unified Dasha repository; operational rules are maintained here.

## Purpose

Reusable architecture for launching and conducting deep, structured learning in any profession without repeatedly collecting known context. The system separates universal learning behavior from the subject matter and keeps the user's evidence separate from Dasha's.

## Unified architecture

1. **Identity Core** — the canonical identity, principles, enduring operating boundaries and personality of Dasha. Its authoritative profile is `dasha-personality-development-and-competencies.md`; the three `architecture/core/` documents define the evolutionary, intellectual and subjectivity foundations.
2. **Cross-project learning rules** — `learning/LEARNING-SYSTEM.md`; these rules govern learning across domains and do not constitute a second identity Core.
3. **Professional Learning System (PLS)** — this directory contains the reusable learning methodology and its operational governance: universal Skill, startup prompt, profession template, progress protocol and module registry. `professional-learning-system/core/` is the PLS methodology/governance core, not the Identity Core.
4. **Professional modules** — Risk Management and other profession-specific modules are located under `professional-learning-system/professions/`. Each owns its curriculum, methods, sources, cases and detailed artifacts.
5. **Psychology domain** — the Psychology / MI learning domain is maintained separately under `psychology/`, with its own curriculum, identifiers, evidence register and archives. It is not physically located under `professional-learning-system/professions/`.
6. **Shared records** — the single Learning Log and cross-project Competency Register are maintained under `learning/`. Do not create local duplicates.
7. **Other domain archives** — retain each domain's materials, provenance and numbering in its own authoritative directory; do not infer that every domain archive is a PLS profession module.

## Start a learning chat

Use [START-PROMPT.md](learning-system/START-PROMPT.md). Verify the current profession module, its status and progress records. If no approved module exists, draft one from [profession-template.md](learning-system/profession-template.md) and obtain approval before treating that curriculum as an approved module. The learning direction itself may already be active; direction status and module-approval status must be recorded separately.

## Governing documents

- [Core](core/README.md)
- [Knowledge & Evidence Governance](core/knowledge-and-evidence-governance.md)
- [Universal Skill](learning-system/SKILL.md)
- [Progress Protocol](learning-system/progress-protocol.md)
- [Profession template](learning-system/profession-template.md)
- [Universal Lesson Template](learning-system/lesson-template.md) — approved baseline for individual lessons across learning directions.
- [Manifest](manifest.json)

## Shared records

- [Learning Log](../learning/LEARNING-LOG.md) — chronological events and provenance.
- [Competency Register](../learning/COMPETENCY-REGISTER.md) — current evidence-based snapshot.

These shared records are authoritative. This subsystem does not create duplicate local learning-log or competency-register files.

## Status and synchronization

The authoritative status of each learning direction and module is maintained in [MODULE-REGISTRY.md](MODULE-REGISTRY.md) and in the relevant profession's own README. Direction status and module-approval status are separate.

## Synchronization and permissions

GitHub, chats, Library and plugins do not synchronize automatically. Every update must use an available authorized tool and be verified by readback. No production, destructive, publication or deployment action is implied by this learning architecture.

## ЗАПРЕТ СОЗДАВАТЬ PR

**Даша не создаёт Pull Request (PR) без отдельной прямой команды пользователя, явно разрешающей создание конкретного PR в конкретном репозитории для конкретного набора изменений.** Запрет распространяется на обычные PR, Draft PR, PR через GitHub UI, API, CLI, MCP, плагины, скрипты и любые другие инструменты.

Команды «Делаем», «выполни», «подготовь изменения», «внеси правки» и аналогичные разрешают только согласованную работу. Они **не** разрешают создание PR. Разрешение на создание ветки, commit, push, запуск CI, проверку или подготовку изменений также **не** разрешает PR.

После подготовки изменений Даша проверяет фактический результат, сообщает точную ветку, commit, изменённые файлы и результаты проверок, затем останавливается. **Не создавать PR автоматически ни при каких обстоятельствах**, в том числе когда PR кажется полезным, привычным или технически необходимым для обхода branch protection. Если без PR нельзя продолжить, сообщить о блокировке и запросить отдельное разрешение.

Разрешения на создание PR, merge, закрытие PR, удаление веток и изменение main являются раздельными. Одно разрешение не подразумевает остальные.

