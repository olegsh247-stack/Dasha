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

- **PR #16 — Enforce project-local learning record boundaries:** открыт в исходном репозитории, head `fix/project-local-learning-record-boundaries`, не слит. Его правило о запрете межпроектных записей конфликтует с новой утверждённой пользователем архитектурой одного Dasha-репозитория с внутренними доменами и едиными центральными реестрами. Содержимое PR #16 сохранено целиком в архиве исходного репозитория: снимок ветки, исходное описание и полный diff. Оно не принято как действующая политика и не заменяет утверждённую архитектуру Dasha.
- **PR #15 — Withdrawn — cross-project records incorrectly included:** закрыт без слияния. Ветка содержит рабочий отчёт reconciliation Learning Log (не утверждённый migration baseline). Отчёт сохранён целиком в архиве исходного репозитория вместе со снимком ветки, исходным описанием PR и полным diff. Он остаётся неутверждённым рабочим документом и не используется как источник истины или разрешение на перенос Psychology/MI.

Вопрос сохранения PR #15 и PR #16 закрыт архивированием: их полные веточные снимки, описания и diff сохранены в Dasha. Отдельное решение об активации этих материалов не требуется; они остаются историческими и неутверждёнными.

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
- Ветки fix/project-local-learning-record-boundaries и fix/historical-record-source-inventory-v1.1.1 полностью сохранены в архиве; их изменения не приняты как действующие документы.
- Удаление исходного репозитория не выполнялось. PR #13 уже слит в Dasha/main; post-merge readback подтвердил наличие всех 214 исходных файловых путей и точное совпадение blob SHA без пропусков и расхождений. Отдельная миграция исходных документов больше не требуется; исходный репозиторий можно вывести из эксплуатации.
- Перенос в Dasha main выполнен. Проверены ссылки и Markdown lint, fingerprints компонентов сверены с Git tree. Полный доступный контентный архив исходного репозитория добавлен через PR #13: 9 веток, 214 файловых экземпляров, 71 уникальный blob, 16 PR с описаниями и полными diff, а также commit metadata. PR #15 и #16 сохранены как исторические артефакты без активации. Архив является полным переносом доступного содержимого веток и PR, но не клоном исходного Git object graph и не включает GitHub Actions artifacts, review discussions, secrets или настройки репозитория.


## Финальная проверка архивирования

- PR #13: merged в `main`, merge commit `9168321477138645e375cde7d8af2044be67be51`.
- После слияния проверено дерево `main`: 214/214 файловых путей, 0 отсутствующих файлов, 0 несовпадений blob SHA.
- Post-merge GitHub Actions: Markdown lint — PASS; Check Markdown links — PASS.
- Все 16 исходных PR имеют сохранённые описания и полные unified diff; PR #15 и #16 остаются историческими артефактами без активации.
- Исходный репозиторий не изменялся и не удалялся. Содержимое, необходимое для продолжения работы в Dasha, перенесено; отдельная миграция больше не блокирует его удаление владельцем.
