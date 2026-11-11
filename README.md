# Даша

**Единая интеллектуальная система: идентичность, универсальные компетенции, обучение, профессиональные домены и рабочие проекты.**

Это переносимая база согласованных инструкций, знаний, истории и проверяемых достижений Даши. Это не копия языковой модели и не полный экспорт переписок.

## Начинать отсюда

1. [DASHA.md](DASHA.md) — краткий bootstrap.
2. [Dasha Core](docs/core/README.md) — единая идентичность и общие правила.
3. [Universal Core Competencies](docs/core/CORE-COMPETENCIES.md) — общие способности.
4. [Professional Learning System](docs/learning-system/README.md) — общая методика обучения.
5. [Architecture 2 — согласованная концепция](docs/architecture/DASHA-V2-ARCHITECTURE.md) — архитектурные принципы, границы и контроль качества.
6. [Структура репозитория](docs/architecture/REPOSITORY-STRUCTURE.md) — целевые каталоги.
7. [Источники истины и синхронизация](docs/architecture/SOURCE-OF-TRUTH-AND-SYNC-CONTRACT.md) — GitHub, Library, plugin и проекты.
8. [План миграции](docs/architecture/MIGRATION-PLAN.md) — этапы и контрольные ворота.
9. [Migration Register: Dasha_Professional](docs/governance/migration/DASHA-PROFESSIONAL-MIGRATION-REGISTER.md) — происхождение перенесённых материалов.
10. [Психология](docs/psychology/README.md) — первый профессиональный домен в процессе миграции.
11. [Текущее состояние](docs/continuity/CURRENT-STATE.md) — актуальный снимок.
12. [Журнал обучения](docs/learning/LEARNING-LOG.md) и [реестр компетенций](docs/learning/COMPETENCY-REGISTER.md).

## Архитектурный принцип

**Одна Даша — много доменов и ролей.** Core задаёт общую личность; домены содержат автономные знания; роли могут использовать несколько доменов; проекты сохраняют собственные источники истины.

## Статус

Dasha v2.0 находится в поэтапной миграции. Core и Learning System частично перенесены в Draft PR #8; адаптация и проверка продолжаются. Psychology остаётся первым мигрируемым доменом, но физическое перемещение его файлов не завершено. Не считать целевую структуру полностью реализованной до прохождения контрольных ворот.

## Источники

Центральный репозиторий Dasha является каноническим источником общих документов после утверждения. Проектные репозитории остаются источниками собственных данных и решений. Library и plugin — производные зеркала/пакеты после проверки, а не конкурирующие источники истины.

Из `Dasha_Professional` перенесены исходные управляющие документы и records с сохранением исходных blob SHA. Полный реестр происхождения и оставшиеся ограничения — в [Migration Register](docs/governance/migration/DASHA-PROFESSIONAL-MIGRATION-REGISTER.md).
