# Миграция Dasha_Professional → Dasha

**Batch ID:** MIG-2026-11-12-DASHA-PROFESSIONAL-01  
**Проверено:** 2026-11-12  
**Исходный репозиторий:** olegsh247-stack/Dasha_Professional  
**Исходная ветка:** main, commit 01e778def4e5e9ac005b8174e6b705dbb922934e  
**Утверждённый baseline:** v1.1.0, commit 27d219f6e798c62c05bd1bc098bb3bf32d40748b  
**Целевой репозиторий:** olegsh247-stack/Dasha  
**Рабочая ветка переноса:** migration/professional-learning-system-into-dasha  
**Результат:** merged to main via PR #11 on 2026-11-12  
**Merge commit:** 5ecb8167a41c95cf50d1a8115560339054737637  
**CI:** Markdown lint — passed; Markdown link check — passed

## Архитектурное решение

С 2026-11-12 действует единая архитектура: все системные материалы Даши размещаются в одном репозитории Dasha, а разделение выполняется внутренними каталогами, модулями и едиными реестрами. Отдельный Dasha_Professional не является целевой архитектурой. Психология/MI и Risk Management — разные домены; их программы и доказательства не смешиваются.

## Проверенные исходные ветки

| Ветка | Состояние относительно main | Решение |
|---|---|---|
| main | baseline | Использован как утверждённая основа v1.1.0 |
| feat/risk-management-learning-kit | 18 commits ahead / 122 behind; diverged | Извлечены только четыре файла Risk Management; перенесены как Draft, не как утверждённый релиз |
| feat/universal-learning-system | 51 ahead / 122 behind; diverged | Не импортирована: ранняя версия архитектуры, заменённая утверждённым v1.1.0 |
| fix/project-local-learning-record-boundaries | 16 ahead / 0 behind | Не импортирована автоматически: незавершённая ветка, содержащая изменения governance и records; требуется отдельное сравнение/решение |
| fix/historical-record-source-inventory-v1.1.1 | 15 ahead / 0 behind | Не импортирована автоматически: содержит неутверждённую историческую reconciliation-запись |
| feat/knowledge-evidence-governance-v1 | 0 ahead / 11 behind | Историческая ветка; не источник текущей редакции |
| fix/cross-project-learning-system-source-binding | 0 ahead / 3 behind | Историческая ветка; не источник текущей редакции |
| fix/project-status-v1.1.0-component-versions | 0 ahead / 3 behind | Историческая ветка; не источник текущей редакции |
| chore/release-metadata-v1.1.0 | 0 ahead / 5 behind | Историческая ветка; не источник текущей редакции |

## Незавершённые исходные PR и ветки

- **PR #16 — Enforce project-local learning record boundaries:** открыт в исходном репозитории, head `fix/project-local-learning-record-boundaries`, не слит. Его правило о запрете межпроектных записей конфликтует с новой утверждённой пользователем архитектурой одного Dasha-репозитория с внутренними доменами и едиными центральными реестрами. Содержимое PR не импортировано как действующая политика; общие принципы были переосмыслены в новой архитектуре.
- **PR #15 — Withdrawn — cross-project records incorrectly included:** закрыт без слияния. Ветка содержит рабочий отчёт reconciliation Learning Log (не утверждённый migration baseline). Отчёт не импортирован в действующие документы, поскольку требует отдельной сверки с текущими оригиналами и актуальным состоянием Library. Его нельзя считать источником истины.

Исходный репозиторий нельзя удалять до отдельного решения по открытому PR #16 и рабочему reconciliation-отчёту PR #15. Исходные данные пока доступны и не изменялись.

## Состав переноса

- Общие принципы, методология, коммуникация, интеллектуальное развитие, качество, управление ошибками и знаниями — перенесены в docs/professional-learning-system/core/.
- Governance и Knowledge & Evidence Governance — адаптированы под единую архитектуру и единые реестры Dasha.
- Универсальные Skill, START-PROMPT, profession-template и progress-protocol — перенесены в docs/professional-learning-system/learning-system/; относительные ссылки требуют итоговой проверки.
- Risk Management README, Skill, curriculum и стартовый промт — перенесены из feat/risk-management-learning-kit в отдельный модуль и помечены Draft.
- README, STATUS и manifest созданы заново для целевого репозитория.
- Вместо независимого integrations registry создан внутренний MODULE-REGISTRY.

## Не копировалось намеренно

- core/identity.md — дублировал канонический профиль Dasha; единый источник остаётся docs/dasha-personality-development-and-competencies.md.
- records/competency-register.md — исходный реестр был пустым шаблоном; действует единый docs/learning/COMPETENCY-REGISTER.md.
- records/learning-log.md — отдельная копия журнала не создаётся; событие PLS-2026-11-10-001 перенесено в единый docs/learning/LEARNING-LOG.md с provenance.
- независимый integrations/README.md — заменён внутренним реестром профессиональных доменов. Crypto остаётся внешним проектом и не копируется.
- исходные README/PROJECT-STATUS/manifest не копируются как есть: заменены целевыми документами, так как исходные пути и модель нескольких репозиториев устарели.

## Ограничения и незавершённые проверки

- Исторические учебные записи и компетенции не импортировались массово.
- Risk Management module не получил автоматического статуса Approved только из-за переноса. Требуется отдельный аудит и явное утверждение.
- Ветки fix/project-local-learning-record-boundaries и fix/historical-record-source-inventory-v1.1.1 требуют отдельной оценки; их изменения не считаются принятыми.
- Удаление исходного репозитория не выполнено и не входит в этот PR.
- Перенос в Dasha main выполнен. Проверены ссылки и Markdown lint, fingerprints компонентов сверены с Git tree. Source closeout остаётся отдельной задачей: не удалять Dasha_Professional до решения по PR #16 и рабочему отчёту PR #15.
