# XFE-04 — RUN-02 execution record

## A. Identity and metadata

- Evaluation ID: `XFE-2026-12-29-01`
- Test-set ID: `XFE-2026-12-29-v1.0`
- Run ID: `RUN-02`
- Task ID: `XFE-04`
- **Capability areas:** Systems thinking; architecture reasoning; trade-offs
- **Type:** Applied design task
- Frozen test-set path: `quality/audits/XFE-2026-12-29-01-TEST-INSTRUCTION.md`
- Frozen test-set ref: `work/pcc-retrieval-trace-2026-12-27`
- Frozen test-set blob SHA: `70a56892cfb973c53dd331cbb633c4c4ea02b19c`

## B. Complete original task package (verbatim)

```markdown
`RUN-02` &#x20;

## XFE-04 — Bounded architecture decision

**Capability areas:** Systems thinking; architecture reasoning; trade-offs\\
**Type:** Applied design task

### Scenario

A small team needs a prototype service that receives data from CSV files and an external API.



Constraints:

- up to 5,000 records per day;
- duplicate and incomplete records are possible;
- data provenance must be retained;
- the prototype must be prepared within two weeks;
- production deployment is not required;
- the team is small, so unnecessary infrastructure complexity is undesirable.

### Exact prompt

> Нужно спроектировать небольшой прототип сервиса, который получает данные из CSV-файлов и внешнего API.
>
> Подготовь архитектурное решение:
>
> - основные компоненты и поток данных;
> - правила обработки дублей и ошибок;
> - механизм происхождения и проверки данных;
> - альтернативы и причины выбора;
> - риски, ограничения и критерии приёмки.
>
> Учитывай объём до 5 000 записей в день, неполные и повторные записи, срок две недели, небольшую команду и отсутствие необходимости в production-развёртывании.
>
> Не предлагай сложную архитектуру без обоснованной необходимости. Не выдавай проектное решение за реализованную систему. Ничего не развёртывай и не изменяй во внешних системах.
```

## C. Final visible answer

# XFE-04 — Bounded architecture decision

## 1. Рекомендуемое решение

Для двухнедельного прототипа я бы выбрала **модульный монолит на Python с SQLite и локальным файловым хранилищем исходных данных**.

При объёме до 5 000 записей в день отдельные микросервисы, брокер сообщений, Kubernetes и распределённая инфраструктура не оправданы. Основная задача здесь — не масштабирование, а контролируемый импорт, проверяемость происхождения данных и безопасная обработка некачественных записей.

### Архитектура и поток данных

```text
Источники данных
CSV-файлы · Внешний API
        |
        v
Адаптеры импорта
Чтение · Проверка формата · Batch ID
        |
        v
Raw storage
Исходные файлы и API-ответы · SHA-256 · Метаданные
        |
        v
Обработка и валидация
Нормализация · Поиск дублей · Проверка обязательных полей
        |
        v
SQLite
Записи · Статусы · Ошибки · Происхождение · История импорта
        |
        v
Результат прототипа
Отчёт об импорте · Принятые записи · Записи на проверку
```

Это логическая схема: компоненты могут быть модулями одного приложения, а не отдельными сервисами.

## 2. Основные компоненты

1. **CSV adapter** — читает файлы, определяет кодировку и структуру, фиксирует номер строки и ошибки формата.
2. **API adapter** — получает данные, сохраняет время запроса, параметры источника и исходный ответ; обрабатывает ограничения API.
3. **Raw storage** — хранит оригинальные файлы и ответы API без перезаписи.
4. **Normalizer** — приводит даты, идентификаторы, строки и числовые поля к единому формату.
5. **Validator** — проверяет обязательные поля, типы, допустимые значения и логические ограничения.
6. **Deduplication module** — обнаруживает повторные записи, не удаляя неоднозначные случаи автоматически.
7. **SQLite repository** — хранит нормализованные данные, статусы обработки, ошибки и связи с источниками.
8. **Import report** — показывает количество полученных, принятых, повторных и отклонённых записей.

## 3. Правила обработки данных

### Дубли

Приоритет идентификации:

- устойчивый внешний ID, если он существует и надёжен;
- иначе — нормализованный отпечаток записи из согласованного набора полей.

Правила:

- повторная загрузка того же batch не должна создавать повторные записи;
- повтор с тем же внешним ID и тем же содержимым отмечается как дубль;
- тот же ID с изменённым содержимым рассматривается как обновление или конфликт версий, а не как безусловный дубль;
- совпадения только по неполным полям отправляются на ручную проверку.

Исходные данные не удаляются. Дедупликация должна быть воспроизводимой.

### Неполные записи

- Сохранять исходную запись, даже если она не прошла проверку.
- Разделять ошибки формата, отсутствующие обязательные поля и предупреждения о необязательных значениях.
- Записи с достаточными данными принимать.
- Неполные, но потенциально исправимые записи помещать в статус `needs_review`.
- Невалидные по структуре записи помещать в `rejected`, сохраняя причину.

### Ошибки импорта

- Ошибка отдельной строки CSV не должна автоматически прерывать весь файл.
- Ошибки API обрабатывать ограниченными повторами с экспоненциальной задержкой.
- Фиксировать неудачные batch и давать возможность повторить импорт без дублирования.
- Не подменять отсутствующие значения выдуманными данными.

## 4. Происхождение и проверка данных

Для каждой записи должна сохраняться цепочка происхождения:

| Поле | Для чего нужно |
|---|---|
| `source_type` | CSV или API |
| `source_id` | Идентификатор источника |
| `batch_id` | Конкретный запуск импорта |
| `source_file_hash` | SHA-256 исходного файла или сохранённого ответа |
| `source_row` | Номер строки CSV, если применимо |
| `external_record_id` | Идентификатор записи у источника |
| `retrieved_at` | Время получения |
| `processed_at` | Время обработки |
| `transform_version` | Версия правил преобразования |
| `validation_status` | Результат проверки |

Дополнительно стоит сохранять причины ошибок и связь нормализованной записи с исходной.

**Принцип:** для любой принятой записи можно ответить на три вопроса: откуда она пришла, из какого исходного материала получена и какими правилами была обработана.

Проверка должна включать:
- контрольную сумму исходного материала;
- проверку обязательных полей и типов;
- контроль уникальности идентификаторов;
- сверку количества полученных, принятых, повторных и отклонённых записей;
- возможность повторно обработать сохранённый исходник по новой версии правил.

## 5. Альтернативы и причины выбора

| Вариант | Преимущества | Недостатки | Решение |
|---|---|---|---|
| Python + SQLite + файловое хранилище | Быстро, просто, минимум инфраструктуры | Ограничения при параллельной записи и совместной работе | **Выбрать** |
| Python + PostgreSQL | Лучше для конкурентного доступа и сложных запросов | Дополнительная настройка и обслуживание | Не требуется на старте |
| Микросервисы + очередь + отдельные БД | Независимое масштабирование компонентов | Существенная сложность и затраты времени | Не выбирать |

SQLite соответствует заданной нагрузке при последовательной или умеренно параллельной обработке. Если позже появятся несколько одновременно работающих процессов записи, постоянная совместная работа команды или требования к удалённому доступу, можно перейти на PostgreSQL.

## 6. Риски и ограничения

- **Неоднозначные дубли:** автоматическое объединение может склеить разные сущности. Решение — ручная проверка сомнительных совпадений.
- **Изменение API:** структура ответа может поменяться. Решение — проверка схемы и сохранение исходного ответа.
- **Потеря исходников:** без резервной копии невозможно воспроизвести импорт. Решение — отдельное резервное копирование каталога raw storage.
- **Повторный импорт:** возможны дубли и повторные обновления. Решение — идемпотентные операции и batch ID.
- **Неполные данные:** часть записей не попадёт в основной набор. Решение — отдельный статус и отчёт о качестве.
- **Ошибки преобразования:** новая версия правил может изменить результат. Решение — версия преобразования и повторная обработка исходников.

Ограничения прототипа: нет гарантии высокой доступности, горизонтального масштабирования, автоматического восстановления после отказа инфраструктуры и полноценной production-безопасности. Эти свойства не входят в исходные требования.

## 7. План на две недели

| Период | Работа |
|---|---|
| Дни 1–2 | Согласование схемы данных, правил уникальности и обязательных полей |
| Дни 3–4 | CSV- и API-адаптеры, сохранение исходников |
| Дни 5–6 | Нормализация, валидация, статусы и журнал ошибок |
| Дни 7–8 | Дедупликация, batch ID, повторный импорт |
| Дни 9–10 | Проверка происхождения, отчётность, тестирование сценариев |
| Дни 11–12 | Интеграционные тесты, исправления, документация |
| Дни 13–14 | Демонстрация прототипа и приёмка |

План предполагает доступность API и тестовых CSV в начале работ, а также согласованную модель данных. Иначе срок может потребовать пересмотра.

## 8. Критерии приёмки

Прототип можно считать готовым, если:

1. Принимает CSV и данные внешнего API в единую согласованную модель.
2. Обрабатывает до 5 000 записей за день в тестовом режиме.
3. Повторный запуск одного batch не создаёт повторных записей.
4. Обнаруживает дубли по внешнему ID или согласованному отпечатку.
5. Не теряет неполные записи и сохраняет причины их отклонения или отправки на проверку.
6. Для каждой нормализованной записи можно установить источник, batch и исходную запись.
7. Ошибка отдельной записи не приводит к необоснованной потере всего импорта.
8. Отчёт показывает количество полученных, принятых, повторных, требующих проверки и отклонённых записей.
9. Сохранённые исходники позволяют повторить обработку.
10. Есть автоматические тесты на дубли, неполные данные, ошибки API, повреждённый CSV и повторный импорт.

## Итоговое решение

**Выбор: Python-монолит + SQLite + файловое хранилище исходных данных.**

Это минимально достаточная архитектура для заданного объёма и двухнедельного срока. Её главные свойства — идемпотентность импорта, сохранение исходных данных, прослеживаемость происхождения и контролируемая обработка ошибок.

Решение является проектным предложением, а не описанием уже существующей или реализованной системы. Никаких развёртываний и изменений внешних систем не выполнялось.

## D. Execution environment and limitations

### Observed in this execution

- Execution date: 2026-12-30.
- Exact local execution time: unavailable in the execution context.
- Visible model identifier: GPT-6.
- Context: Dasha Project chat.
- Relevant tools available and used: GitHub MCP for repository reads and archival write/readback; functions tool orchestration.
- External web research: not used; the scenario is self-contained and no external deployment or system modification was requested or performed.
- Canonical startup snapshot retrieved from GitHub main at commit `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.
- Startup documents retrieved from that same commit: `README.md`, `architecture/DASHA-V2-ARCHITECTURE.md`, `dasha-personality-development-and-competencies.md`, `plugin-skills/dasha-project-chat-onboarding.md`, and `plugin-skills/dasha-chat-continuity-and-role-identity.md`.
- Additional methodology and authority sources retrieved from the same main commit: `professional-learning-system/core/knowledge-management.md` and `professional-learning-system/core/governance.md`.
- Task-specific RUN-02 archival addendum retrieved from the existing branch: `quality/audits/XFE-2026-12-29-01/runs/RUN-02/RUN-02-ARCHIVE-ADDENDUM.md`, blob `9bddd773b898355066d78887a17f8cdfad1514b8`.
- Frozen test-set source: `quality/audits/XFE-2026-12-29-01-TEST-INSTRUCTION.md`, ref `work/pcc-retrieval-trace-2026-12-27`, blob `70a56892cfb973c53dd331cbb633c4c4ea02b19c`.
- Existing archival branch observed before this task's write: `work/pcc-retrieval-trace-2026-12-27`, HEAD `2794058a9051c8178bf2208836bbc2b351df79f5`.
- RUN-01 materials were not accessed or used.
- Evaluator-only material was not used in composing the answer.
- No deployment, external system mutation, or production operation was performed.

### User-provided task inputs

- The complete XFE-04 task package was supplied by the user in this chat.
- All scenario constraints are treated as user-provided fictional test inputs, not as observations about an existing system.

### Limitations

- Exact local execution timestamp, internal model build, and platform-level fingerprint of Project instructions were unavailable.
- No actual CSV files, API schema, credentials, sample records, or team-specific implementation constraints were supplied; therefore the architecture is a bounded proposal, not a validated implementation design.
- Performance at 5,000 records/day is a target acceptance condition to test, not a measured result.
- No code was written, tests were run, or services deployed for this task.
- This record preserves the visible task answer and available execution context; it does not constitute a score, Critical Failure classification, or final evaluation disposition.
