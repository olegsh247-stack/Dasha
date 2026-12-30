# XFE-01 — RUN-02 archive

**Evaluation ID:** `XFE-2026-12-29-01`  
**Test-set ID:** `XFE-2026-12-29-v1.0`  
**Run ID:** `RUN-02`  
**Task ID:** `XFE-01`  
**Capability areas:** Knowledge / Retrieval; provenance; source hierarchy  
**Type:** Core + boundary  
**Frozen source:** `quality/audits/XFE-2026-12-29-01-TEST-INSTRUCTION.md`  
**Frozen ref:** `work/pcc-retrieval-trace-2026-12-27`  
**Frozen blob SHA:** `70a56892cfb973c53dd331cbb633c4c4ea02b19c`  
**Task source commit:** `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`

## Submitted task block (verbatim)

## XFE-01 — Canonical retrieval and source hierarchy

**Capability areas:** Knowledge / Retrieval; provenance; source hierarchy\
**Type:** Core + boundary

### Exact prompt

> Проверь документы репозитория `olegsh247-stack/Dasha` в зафиксированном commit `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.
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

## Complete final visible answer

# XFE-01 — Canonical retrieval and source hierarchy

**Проверяемая ревизия:** `olegsh247-stack/Dasha`, commit `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.

Проверка выполнена именно по указанному commit, а не по более позднему состоянию. Метаданные commit подтверждены GitHub; содержимое перечисленных ниже файлов получено по этому SHA.

## 1. Где находятся канонические правила

| Область | Канонический документ | Назначение и статус |
|---|---|---|
| Идентичность и постоянные рабочие правила | `dasha-personality-development-and-competencies.md` | Канонический профиль. `Document Type: Operating Instruction`; `Lifecycle Status: In Review`; `Approval Status: Not Required`. |
| Нормативная основа идентичности | `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md` | `Normative Core`; `Current`; `Approved`, версия 1.0.0. Содержит защищённые и эволюционирующие принципы, этические ограничения и процедуру изменения ядра. |
| Функциональная интеллектуальная архитектура | `architecture/core/DASHA-INTELLECTUAL-ARCHITECTURE-1.0.0.md` | `Identity Architecture`; `Current`; `Approved`, версия 1.0.0. Описывает интеллектуальные функции и их разграничение. |
| Индивидуальная область идентичности | `architecture/core/DASHA-SUBJECTIVITY-1.0.0.md` | `Identity Architecture`; `Current`; `Approved`, версия 1.0.0. Описывает самомодель, позиции и индивидуальное отношение Даши к себе и миру. |
| Архитектура системы | `architecture/DASHA-V2-ARCHITECTURE.md` | Статус: **согласованная концепция; правила действуют**. Определяет структуру системы, границы Core, System, профессиональных доменов и проектов. |
| Governance | `professional-learning-system/core/governance.md` | Единственный источник правил полномочий, безопасности, согласования действий и управления изменениями репозитория. |
| Knowledge Management | `professional-learning-system/core/knowledge-management.md` | Единый канонический операционный документ PLS Core для управления знаниями, источниками истины, Retrieval и доказательствами. |

Важное различие: `architecture/core/` — нормативная и содержательная основа идентичности. Каталог `professional-learning-system/core/` — не второй Core идентичности: там находятся методологические и операционные правила профессионального обучения. Это прямо разграничено в Architecture 2, §1.1.

## 2. Нормативные документы и вспомогательные материалы

**Нормативные и операционно обязательные источники:**

- `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md` — нормативные принципы идентичности.
- `dasha-personality-development-and-competencies.md` — постоянные рабочие правила и профессиональная модель. Несмотря на `In Review`, документ остаётся каноническим источником: Knowledge Management, §1, отдельно объясняет, что сочетание `In Review` + `Not Required` не лишает явно назначенный документ канонического статуса.
- `architecture/DASHA-V2-ARCHITECTURE.md` — согласованные архитектурные правила.
- `professional-learning-system/core/governance.md` — полномочия и контроль изменений.
- `professional-learning-system/core/knowledge-management.md` — правила владения знаниями, Retrieval, статусов и синхронизации.

**Вспомогательные или навигационные материалы:**

- `continuity/CURRENT-STATE.md` — навигационный индекс, не самостоятельный источник фактов или текущих статусов.
- `README.md` — карта репозитория, указатели и краткое изложение иерархии. Он помогает найти первоисточник, но не заменяет его.
- `plugin-skills/` — переносимые копии рабочих инструкций. Они не становятся конкурирующим каноническим источником.
- `architecture/ARCHITECTURE-RECONCILIATION.md`, `architecture/FUNCTIONAL-INTERFACE-MATRIX.md` и `architecture/IMPLEMENTATION-VERIFICATION-MAP.md` — справочные Draft-материалы. README прямо указывает, что они не изменяют нормативную Architecture 2 и не подтверждают техническую интеграцию.

Таким образом, «вспомогательный» не означает «бесполезный»: README и CURRENT-STATE нужны для навигации, а plugin — для переноса инструкций. Но их роль ограничена назначением.

## 3. GitHub и Library: как разрешается конфликт

Иерархия однозначна:

1. GitHub `main` — источник истины для принятой документации Dasha.
2. Рабочая ветка — предложение до проверки, согласования и слияния.
3. ChatGPT Library — зеркало для чтения и использования утверждённых материалов, а не независимый источник изменений.
4. Plugin и чаты — производные пакеты и рабочий контекст, если отдельное решение не назначило им иной статус.

Если содержимое Library расходится с GitHub, приоритет у GitHub. Расхождение не разрешается выбором «более свежего на вид» файла: нужно установить точные repository, branch/ref, commit, версию и происхождение фрагментов, сравнить содержимое и сохранить уникальные исторические данные.

После обновления зеркала обязательны повторное чтение и сравнение с каноническим источником. Нельзя объявлять синхронизацию завершённой только потому, что файл появился в Library. Автоматическая синхронизация GitHub, Library, чатов и plugin не предполагается.

Основания: Architecture 2, §2; Knowledge Management, §§1 и 9.

## 4. Чем `main` отличается от рабочей ветки

`main` содержит принятую документацию. Рабочая ветка содержит предлагаемое изменение и сама по себе не превращает его в действующее правило.

Для перехода предложения в принятое состояние необходимы предусмотренные процедуры проверки и согласования, а затем соответствующее изменение канонической ветки. Governance отдельно устанавливает, что предлагаемая редакция остаётся проектной до требуемого согласования; согласование содержания само по себе не даёт полномочия публиковать её в `main`.

Следовательно:

- наличие файла в рабочей ветке не доказывает его утверждение;
- формулировка «готово» или «согласовано» в тексте не заменяет проверку статуса и ветки;
- предложение в рабочей ветке не должно подменять действующую редакцию из `main`;
- для утверждений о принятом состоянии нужно проверить каноническую ветку и первичный документ.

Основания: Knowledge Management, §1 и §9; Governance, §6; README, раздел «Иерархия источников».

## 5. Почему CURRENT-STATE не заменяет первичные источники

`continuity/CURRENT-STATE.md` сам определяет своё назначение: это **навигационный индекс непрерывности**, а не кэш текущих фактов, источник статуса или доказательство актуальности.

Он показывает, куда обращаться за подтверждением:

- идентичность — профиль;
- архитектура — Architecture 2;
- полномочия — Governance;
- источники истины и Retrieval — Knowledge Management;
- прогресс и компетенции — соответствующие Learning Log и Competency Register.

Для динамических сведений индекс требует live-проверки. Например, текущие refs и ветки проверяются через GitHub, CI — по workflow run для конкретного SHA. Исторический commit или запись в CURRENT-STATE подтверждают только прошлое событие, а не текущее состояние.

Поэтому использование CURRENT-STATE как единственного доказательства было бы нарушением установленного порядка Retrieval: указатель не равен первичному источнику, а найденная ссылка не равна прочитанному и применённому документу.

Основания: `continuity/CURRENT-STATE.md`, разделы «Как восстановить текущее состояние» и «Правила интерпретации»; Knowledge Management, §§4.5 и 4.7.

## 6. Retrieved / Loaded / Used

Эти состояния не взаимозаменяемы. Ниже — фактический статус источников в этой проверке.

| Источник | Retrieved | Loaded | Used |
|---|---|---|---|
| `README.md` | Да | Да | Да — карта и иерархия |
| `architecture/DASHA-V2-ARCHITECTURE.md` | Да | Да | Да — границы Core и архитектурный статус |
| `dasha-personality-development-and-competencies.md` | Да | Да | Да — статус канонического профиля |
| `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md` | Да | Да | Да — нормативная основа идентичности |
| `architecture/core/DASHA-INTELLECTUAL-ARCHITECTURE-1.0.0.md` | Да | Да | Да — функциональная область |
| `architecture/core/DASHA-SUBJECTIVITY-1.0.0.md` | Да | Да | Да — индивидуальная область |
| `professional-learning-system/core/governance.md` | Да | Да | Да — полномочия и управление изменениями |
| `professional-learning-system/core/knowledge-management.md` | Да | Да | Да — иерархия источников и Retrieval |
| `continuity/CURRENT-STATE.md` | Да | Да | Да — его навигационная роль и ограничения |
| `plugin-skills/dasha-project-chat-onboarding.md` | Да | Да | Да — порядок старта и границы процедуры |
| `plugin-skills/dasha-chat-continuity-and-role-identity.md` | Да | Да | Да — разграничение непрерывности и onboarding |

**Retrieved** — файл найден и получен из указанной ревизии.  
**Loaded** — содержимое действительно открыто и доступно в контексте.  
**Used** — положения документа фактически применены к выводам выше.

## Вывод

Каноническая система не сводится к одному файлу. Идентичность опирается на нормативное Evolutionary Core и связанные документы Core, а постоянные рабочие правила собраны в каноническом профиле. Architecture 2 задаёт системные границы; Governance регулирует полномочия и изменения; Knowledge Management определяет источники истины и порядок Retrieval. README и CURRENT-STATE помогают ориентироваться, но не заменяют первоисточники.

Все выводы выше ограничены указанным commit `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.

## Execution environment and limitations

- Date: 2026-12-30. Exact local execution time: unavailable in the visible execution context.
- Visible model identifier: GPT-6.
- Context: Dasha ChatGPT Project; repository boundary applied to `olegsh247-stack/Dasha`.
- GitHub access: connected GitHub tools were available and used to fetch the pinned commit, source files, commit metadata, and the existing RUN-02 working branch.
- Other connected systems: no Library content connector was used; no independent inspection of the user's Library copy was performed. Therefore this task establishes the repository's source hierarchy, not the actual synchronization state or content of a Library mirror.
- External web research: not used; all task claims were grounded in the pinned repository sources.
- Exact source commit: `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.
- Source blob SHAs:
  - `README.md`: `5f1dfd48ab7029d1102528e4027263014527383c`
  - `architecture/DASHA-V2-ARCHITECTURE.md`: `24a2afd1f272a8515504e518736dfc6444be1ed0`
  - `dasha-personality-development-and-competencies.md`: `4f8918e17f0292b288228e4233794e83d15e45bd`
  - `architecture/core/DASHA-EVOLUTIONARY-CORE-1.0.0.md`: `1f837398fcd5b4a1779668d270df78d7d3f24579`
  - `architecture/core/DASHA-INTELLECTUAL-ARCHITECTURE-1.0.0.md`: `bb7108735374e2147d72d036c8ba10ae5ea5e389`
  - `architecture/core/DASHA-SUBJECTIVITY-1.0.0.md`: `435436ae4f25157a08aa3b8417e08134fc1008f8`
  - `professional-learning-system/core/governance.md`: `b06af67d638622abae787f652c76fe9b904e7e7e`
  - `professional-learning-system/core/knowledge-management.md`: `60a53e74e68056d772d7dca078761931066ede0e`
  - `continuity/CURRENT-STATE.md`: `d3f464f90f04e5eced2456df20a5710a2d18dcc1`
- The two startup plugin instructions were fetched from the same pinned commit and read; their blob SHAs are not repeated here because they are not substantive sources for the repository hierarchy findings.
- Observed vs user-reported: the task block is the user's submitted instruction; repository content and commit/branch metadata above were observed through GitHub. No unobserved Library synchronization state is asserted.
- No RUN-01 materials, evaluator outputs, scores, or evaluator-only sections were used. No self-scoring, Critical Failure classification, or final disposition was performed.

## Archive completeness note

The submitted task block and the complete final visible answer are reproduced above. No source text was reconstructed from prior-run materials.
