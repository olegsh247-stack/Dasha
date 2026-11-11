# Dasha_Professional → Dasha: реестр миграции

**Дата исходного снимка:** 2026-11-11  
**Источник:** `olegsh247-stack/Dasha_Professional`, branch `main`  
**Source tree SHA:** `01e778def4e5e9ac005b8174e6b705dbb922934e`  
**Цель:** `olegsh247-stack/Dasha`, branch `architecture/dasha-v2-foundation`  
**Статус:** миграция основных управляющих документов выполнена на рабочей ветке; архитектурная адаптация и валидация продолжаются.

## 1. Принцип сохранения перед удалением источника

Поскольку исходный репозиторий планируется удалить, точные копии исходных документов сохранены в:

`docs/archive/source-repositories/Dasha_Professional/main-2026-11-11/`

Для точных копий Git blob SHA в destination совпадает с исходным blob SHA. Это подтверждает побайтовую идентичность Git blob, а не только совпадение названия.

Архив сохраняет все 25 отслеживаемых файлов source tree на дату снимка, включая технические конфигурации. Git commit history, issues, PR и настройки самого GitHub-репозитория не клонируются; сохранён именно полный набор tracked file contents текущего снимка.

## 2. Дополнительный источник идентичности в центральном Dasha

Файл `docs/dasha-personality-development-and-competencies.md` в репозитории Dasha, source blob SHA `d231f2e203ce512876c2f00cfa5f5526e58b0c08`, является действующим исходным профилем, который необходимо учитывать при утверждении нового Core. Он содержит как универсальные правила идентичности, так и психологическую профессиональную специализацию. Новая `docs/core/IDENTITY.md` отделяет универсальную идентичность; психологические части должны быть проверены и отнесены к домену Psychology, не потеряв исторический контекст. Исходный файл пока не удаляется и остаётся в репозитории до завершения Gate 3.

## 3. Core — исходные документы

| Исходный путь | Source blob SHA | Destination |
|---|---|---|
| `core/README.md` | `f3c0b2e9b591ee6e8f28aa285ece0b25f4360d63` | archive exact copy |
| `core/identity.md` | `052a118764edc0fa7ca8a82275a274e513e2282c` | archive exact copy; adapted identity created separately |
| `core/principles.md` | `fd639a27c2ce893f745a828096eebea923442b80` | archive + `docs/core/PRINCIPLES.md` exact copy |
| `core/methodology.md` | `61df04b9cde84036300bd2eac6c957ee3316acfa` | archive + `docs/core/METHODOLOGY.md` exact copy |
| `core/intellectual-development.md` | `c354089136ea05784fde11fd32c636253e1aec56` | archive + `docs/core/INTELLECTUAL-DEVELOPMENT.md` exact copy |
| `core/quality.md` | `68876c3af911d1e3b194dca343d2491ea8402151` | archive + `docs/core/QUALITY.md` exact copy |
| `core/error-management.md` | `8ccd5bd1f4cf0de0a89eb55a90ddd2a803a4b7ee` | archive + `docs/core/ERROR-MANAGEMENT.md` exact copy |
| `core/communication.md` | `9c6dbdd4386b2a243bb8b250cf4a8aa14a4a4144` | archive + `docs/core/COMMUNICATION.md` exact copy |
| `core/knowledge-management.md` | `2da8036e79a70ce2bcbfba1904f728d678b97833` | archive + `KNOWLEDGE-MANAGEMENT-SOURCE.md`; adapted canonical document created |
| `core/governance.md` | `5b44196a3a6f2633f28c837eab06b9eba5f9d8d0` | archive + `GOVERNANCE-SOURCE.md`; adapted canonical document created |
| `core/knowledge-and-evidence-governance.md` | `b42724dfd3519417ce231ad25e6eed30f6c0a105` | archive + `KNOWLEDGE-EVIDENCE-GOVERNANCE-SOURCE.md`; adapted canonical document created |

Новые файлы:
- `docs/core/README.md` — единый индекс Core;
- `docs/core/IDENTITY.md` — единая идентичность без привязки к одной профессии;
- `docs/core/CORE-COMPETENCIES.md` — общие компетенции, без присвоения уровней;
- `docs/core/GOVERNANCE.md`, `KNOWLEDGE-MANAGEMENT.md`, `KNOWLEDGE-EVIDENCE-GOVERNANCE.md` — адаптированные управляющие документы.

## 4. Professional Learning System

| Исходный путь | Source blob SHA | Destination |
|---|---|---|
| `learning-system/README.md` | `6f179cd519897a1dd752a1b9263e240a7aa37604` | archive + `docs/learning-system/README.md` |
| `learning-system/SKILL.md` | `432596b2a032c01bc777dced0091381b1b6b7a08` | archive + `docs/learning-system/LEARNING-SYSTEM.md` |
| `learning-system/START-PROMPT.md` | `9e40f73a09b9ee737ad2273169b42024e16b0007` | archive + `docs/learning-system/START-PROMPT.md` |
| `learning-system/profession-template.md` | `e1f256ea2db114ea6119313efa3fcbd814eb2cb6` | archive + `docs/learning-system/PROFESSION-TEMPLATE.md` |
| `learning-system/progress-protocol.md` | `4d980fa33ddc77b9612359a0b75c3147c3778dde` | archive + `docs/learning-system/OPERATING-PROTOCOL.md` |

Эти файлы перенесены точно. Внутренние ссылки и упоминания прежнего репозитория требуют адаптации и проверки до признания Learning System готовой.

## 5. Дополнительно сохранённые исходные записи

Сохранены точные копии:
- `records/README.md` — `a3612e0b30c4fdd2b1481308dbe9266b65e1ffe3`;
- `records/competency-register.md` — `8957726e67ce3e714a9db4a78d8b9006d4f19727`;
- `records/learning-log.md` — `e1a5e3acc1193bc661df53badbc8abe2f7e63dbc`;
- `manifest.json` — `456c38ecf4ca3497a372db744429b650be24c63d`;
- `PROJECT-STATUS.md` — `be4fded3fbb008e0fa90e5361a72b3eef868335c`;
- root `README.md` — `59dddca0fb57867d0f43a40227ecd57ef9d5e631`;
- `integrations/README.md` — `6161bcbf049ab0e8e992b7f21c6ef0337cf87b8b`.

Эти записи являются историческими источниками, а не действующими реестрами Dasha. Их нельзя автоматически сливать с психологическим журналом или центральным реестром Dasha.

Дополнительно сохранены технические файлы: `.github/workflows/quality.yml` — `708d4d3ac5017b7338e5d3127923a90ac7b214f5`; `.markdownlint-cli2.jsonc` — `ff69e205c483713f0111b745c76d1de8aa3e6ca0`.

## 6. Обнаруженное расхождение в исходном manifest

В исходном `manifest.json` заявлен fingerprint `f41d13a8...` для `core/knowledge-and-evidence-governance.md`, тогда как фактический Git blob SHA на source `main` — `b42724dfd3519417ce231ad25e6eed30f6c0a105`.

Исходный manifest сохранён без исправления как исторический артефакт. Расхождение нельзя переносить в новый manifest. Перед утверждением новой записи fingerprint должен быть повторно вычислен и проверен.

## 7. Что не означает эта миграция

- Это не означает, что Core и Learning System уже полностью утверждены.
- Это не означает, что уровни компетенций перенесены или повышены.
- Это не означает, что Library или plugin синхронизированы.
- Это не означает, что весь Git commit history исходного репозитория сохранён.
- Это не означает, что исходный репозиторий удалён.

## 8. Проверки перед удалением исходного репозитория

- [x] Проверить readback всех 25 архивных копий и blob SHA: 25 точных совпадений, 0 расхождений.
- [x] Проверить относительные ссылки в ключевых активных документах Core, Learning System, архитектуры и навигации: ошибок не найдено. Полный аудит всех legacy-ссылок остаётся частью Gate 3/4.
- [x] Сверить source manifest с фактическими blob SHA: расхождение для knowledge-and-evidence-governance.md обнаружено и задокументировано; исходный manifest сохранён без исправления.
- [x] Сохранить все 25 tracked files исходного source tree, включая Core, Learning System, records, manifest, project status, README, integrations и CI/lint-конфигурацию.
- [ ] Решить отдельно, требуется ли сохранять Git commit history, PR/issues и настройки GitHub source repo: они не входят в snapshot tracked files.
- [ ] Получить подтверждение пользователя о завершении проверки и готовности к удалению.

До выполнения этих пунктов удалять исходный репозиторий не следует.
