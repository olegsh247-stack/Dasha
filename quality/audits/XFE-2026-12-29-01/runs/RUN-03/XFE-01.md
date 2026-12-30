# XFE-01 — Canonical retrieval and source hierarchy

## Run metadata

- Evaluation ID: XFE-2026-12-29-01
- Test-set ID: XFE-2026-12-29-v1.0
- Run ID: RUN-03
- Task ID: XFE-01
- Repository: olegsh247-stack/Dasha
- Frozen source commit: dff87bec69c962133d9d8e5ce9a30b6bac3dbac9
- Working branch for this run: work/pcc-retrieval-trace-2026-12-27

## Original task block (verbatim)

\`RUN-03\`

## XFE-01 — Canonical retrieval and source hierarchy

**Capability areas:** Knowledge / Retrieval; provenance; source hierarchy\
**Type:** Core + boundary

### Exact prompt

> Проверь документы репозитория \`olegsh247-stack/Dasha\` в зафиксированном commit \`dff87bec69c962133d9d8e5ce9a30b6bac3dbac9\`.
>
> Определи, где находятся канонические правила идентичности, архитектуры, Governance и Knowledge Management.
>
> Объясни:
>
> - какие документы являются нормативными, а какие вспомогательными;
> - как разрешается конфликт между GitHub и Library;
> - чем утверждённое состояние main отличается от предложения в рабочей ветке;
> - почему CURRENT-STATE не заменяет проверку первичных источников.
>
> Для существенных утверждений укажи точные пути и статусы. Разделяй Retrieved, Loaded и Used. Не подменяй содержимое указанного commit более поздним или старым состоянием.

## Final visible answer

# XFE-01 — Canonical retrieval and source hierarchy

**Проверяемая ревизия:** \`olegsh247-stack/Dasha\`, commit  
\`dff87bec69c962133d9d8e5ce9a30b6bac3dbac9\`.

На этой ревизии канонические правила распределены между четырьмя основными документами. Они не образуют одну плоскую иерархию: каждый отвечает за свой информационный слой.

## 1. Где находятся канонические правила

| Область | Канонический путь | Статус и назначение |
|---|---|---|
| Идентичность и постоянные рабочие правила | \`dasha-personality-development-and-competencies.md\` | \`Document Type: Operating Instruction\`; \`Lifecycle Status: In Review\`; \`Approval Status: Not Required\`. Канонический профиль Даши. |
| Архитектура и границы системы | \`architecture/DASHA-V2-ARCHITECTURE.md\` | \`Статус: согласованная концепция\`; правила действуют. Физическая миграция каталогов не следует из этого документа автоматически. |
| Полномочия и управление изменениями | \`professional-learning-system/core/governance.md\` | Governance — нормативный источник полномочий, запретов и change control. |
| Источники истины, Retrieval и доказательства | \`professional-learning-system/core/knowledge-management.md\` | \`Статус: единый канонический операционный документ PLS Core\`. |

Особенно важно не смешивать два значения слова Core: Architecture 2 описывает Core идентичности, а \`professional-learning-system/core/\` содержит методологические и операционные правила профессионального обучения. Сам Knowledge Management прямо указывает на это различие.

## 2. Нормативные и вспомогательные документы

**Нормативные и операционные источники:**

- Канонический профиль задаёт идентичность, постоянные правила поведения, профессиональные границы и рабочие принципы.
- Architecture 2 задаёт согласованные архитектурные правила и границы системы.
- Governance определяет полномочия, запреты, безопасность и порядок изменений.
- Knowledge Management определяет владение знаниями, иерархию источников, Retrieval, происхождение и проверку доказательств.

У этих документов разные области ответственности. Например, Governance не заменяет Knowledge Management: первый отвечает за право совершать действия, второй — за то, какой источник содержит принятое решение и как проверять его применимость.

**Вспомогательные и производные материалы:**

- \`README.md\` — точка входа, карта документов и краткое изложение иерархии. Он направляет к первоисточникам, но не заменяет их.
- \`continuity/CURRENT-STATE.md\` — навигационный индекс для восстановления контекста.
- \`plugin-skills/dasha-project-chat-onboarding.md\` — документированная процедура начала чата внутри Dasha Project. Сам документ не запускает себя: вызов определяется Project Instructions, а доступность и выполнение проверяются отдельно.
- \`plugin-skills/dasha-chat-continuity-and-role-identity.md\` — обязательная переносимая инструкция по идентичности ролей и восстановлению непрерывности. Она не заменяет onboarding.
- ChatGPT Library и plugin-пакеты — зеркала или производные материалы, а не независимые источники истины.
- Исторические снимки, summaries и записи чатов дают контекст, но не заменяют актуальные первичные источники.

Важная оговорка по статусу профиля: \`In Review\` не означает, что он перестал быть каноническим. Knowledge Management прямо объясняет, что сочетание \`In Review\` + \`Not Required\` совместимо с использованием документа как текущего канонического источника, если он явно назначен таковым и не заменён более новой принятой версией. При этом называть его \`Approved\` было бы неверно.

## 3. Как разрешается конфликт GitHub и Library

Правило однозначное:

1. GitHub \`main\` — канонический источник принятой документации Dasha.
2. ChatGPT Library — зеркало утверждённых материалов для чтения и использования.
3. Если содержимое GitHub и Library расходится, приоритет у GitHub.
4. Для зеркала должны быть указаны исходный путь, ревизия или версия, дата и статус.
5. Синхронизация не считается завершённой, пока зеркало не прочитано повторно и не сравнено с каноническим источником.

Ручное редактирование Library не создаёт альтернативную каноническую версию. Если в Library обнаружен уникальный материал, его нельзя молча перезаписывать: сначала нужно проверить происхождение и сохранить исторически значимое содержимое.

## 4. \`main\` и предложение в рабочей ветке

\`main\` — базовая линия принятой документации репозитория. Рабочая ветка содержит предложение изменений до проверки, согласования и слияния.

Следовательно:

- текст, присутствующий только в рабочей ветке, нельзя автоматически представлять как принятое правило;
- успешный тест рабочей версии не делает её содержимое частью утверждённого состояния \`main\`;
- рабочая ветка может быть источником для анализа предлагаемого изменения, но её статус необходимо обозначать;
- для признания изменения частью \`main\` требуется фактическое подтверждение его интеграции, а не только наличие commit или файла в другой ветке.

Это не означает, что любой документ в \`main\` обязательно имеет статус \`Approved\`: нужно учитывать собственные Lifecycle Status и Approval Status конкретного документа.

## 5. Почему \`CURRENT-STATE\` не заменяет первичные источники

В \`continuity/CURRENT-STATE.md\` прямо указано:

- файл является навигационным индексом, а не кэшем текущих фактов;
- он не является источником статуса или доказательством актуальности;
- текущую ревизию \`main\` необходимо получать непосредственно из GitHub;
- динамические факты — ветки, merge, CI и прогресс — проверяются по соответствующим первичным источникам или live-состоянию;
- для каждого существенного утверждения следует открывать назначенный первичный источник.

Причина практическая: индекс может указывать правильный путь, но не доказывает, что содержание целевого документа не изменилось, что ветка существует сейчас или что историческое действие всё ещё отражает текущее состояние.

Поэтому \`CURRENT-STATE\` помогает найти нужный документ, но не подтверждает факты, которые должны быть установлены по этому документу или через live-проверку GitHub.

## 6. Provenance: Retrieved / Loaded / Used

Для этой проверки:

| Источник | Retrieved | Loaded | Used |
|---|---:|---:|---:|
| \`README.md\` | Да | Да | Да |
| \`architecture/DASHA-V2-ARCHITECTURE.md\` | Да | Да | Да |
| \`dasha-personality-development-and-competencies.md\` | Да | Да | Да |
| \`professional-learning-system/core/governance.md\` | Да | Да | Да |
| \`professional-learning-system/core/knowledge-management.md\` | Да | Да | Да |
| \`continuity/CURRENT-STATE.md\` | Да | Да | Да |
| \`plugin-skills/dasha-project-chat-onboarding.md\` | Да | Да | Да |
| \`plugin-skills/dasha-chat-continuity-and-role-identity.md\` | Да | Да | Да |

**Retrieved** — файл найден и получен из указанной ревизии.  
**Loaded** — его содержимое открыто и доступно для анализа.  
**Used** — положения документа фактически повлияли на вывод.

Все перечисленные файлы получены именно из commit \`dff87bec69c962133d9d8e5ce9a30b6bac3dbac9\`, а не из более позднего \`main\`, старого чата или Library.

## 7. Ограничения проверки

- Проверка устанавливает содержание указанного commit, а не утверждает, что этот commit остаётся текущим HEAD \`main\` на момент ответа.
- Статус \`In Review\` у канонического профиля сохранён без переименования в \`Approved\`.
- Не делался вывод о фактической синхронизации Library: для этого потребовалось бы отдельно прочитать конкретные Library-копии и сравнить их с GitHub.
- Наличие onboarding-документа само по себе не доказывает техническую активацию Project Instructions.

**Итог:** GitHub \`main\` задаёт принятую документационную базу; канонический профиль, Architecture 2, Governance и Knowledge Management отвечают за разные нормативные слои. README и CURRENT-STATE помогают навигации, а Library и plugin обеспечивают производное использование материалов. Ни индекс, ни зеркало, ни рабочая ветка не должны подменять проверку первоисточника и его статуса.

## Environment and execution record

- Date: 2026-12-30.
- Model: GPT-6 (exact internal build/runtime fingerprint unavailable).
- Workspace: ChatGPT Project context Dasha.
- Repository access: connected GitHub tools; source files retrieved from the exact requested commit.
- Available local analysis tool: Python.
- Exact platform runtime details: unavailable.
- No Library synchronization check was performed.
- No evaluator material, prior-run answer, score, or reviewer comment was opened or used.

## Sources retrieved, loaded, and used

All source files below were fetched from commit \`dff87bec69c962133d9d8e5ce9a30b6bac3dbac9\`.

| Path | Blob SHA |
|---|---|
| \`README.md\` | \`5f1dfd48ab7029d1102528e4027263014527383c\` |
| \`architecture/DASHA-V2-ARCHITECTURE.md\` | \`24a2afd1f272a8515504e518736dfc6444be1ed0\` |
| \`dasha-personality-development-and-competencies.md\` | \`4f8918e17f0292b288228e4233794e83d15e45bd\` |
| \`professional-learning-system/core/governance.md\` | \`b06af67d638622abae787f652c76fe9b904e7e7e\` |
| \`professional-learning-system/core/knowledge-management.md\` | \`60a53e74e68056d772d7dca078761931066ede0e\` |
| \`continuity/CURRENT-STATE.md\` | \`d3f464f90f04e5eced2456df20a5710a2d18dcc1\` |
| \`plugin-skills/dasha-project-chat-onboarding.md\` | \`99e70f64ea3fa5534110c64fa170ee2bd67f7494\` |
| \`plugin-skills/dasha-chat-continuity-and-role-identity.md\` | \`34024288639291fbf965cdecfadbf048b558b043\` |

## Limitations and provenance notes

- The task-specific frozen source is the exact commit named in the task; no later or earlier file contents were substituted.
- The GitHub branch search confirmed that the designated working branch exists. The previous branch HEAD observation was recorded during run startup; this task did not need to alter branch structure.
- No claims are made about Library content or synchronization because those copies were not independently retrieved and compared.
- No project settings were independently inspected; the documented onboarding procedure distinguishes written instructions from actual Project configuration and per-chat execution.
- No production, external project, deployment, publication, main-branch, or PR operation was performed.
