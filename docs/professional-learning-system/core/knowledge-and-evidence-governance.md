# Knowledge & Evidence Governance

**Scope:** единые правила источников истины, обучения, доказательств и миграции внутри репозитория Dasha.

## 1. Канонические источники

| Назначение | Канонический путь |
|---|---|
| Идентичность и постоянные правила Даши | `docs/dasha-personality-development-and-competencies.md` |
| Межпроектное обучение | `docs/learning/LEARNING-SYSTEM.md` |
| Хронология событий | `docs/learning/LEARNING-LOG.md` |
| Текущий снимок компетенций | `docs/learning/COMPETENCY-REGISTER.md` |
| Текущий статус | `docs/continuity/CURRENT-STATE.md` |
| Предметная программа и доказательства | Соответствующий канонический каталог домена/профессии в репозитории Dasha |
| Проектные факты, решения, код и данные | Репозиторий или система соответствующего внешнего проекта |
| Полные архивные первоисточники | Канонический архив соответствующего домена с явной маркировкой происхождения |
| Исполняемая конфигурация Dasha Assistant | Plugin: компактное ядро, маршрутизатор и указатели, не полный архив |

GitHub `main` — источник истины для принятой документации этого репозитория. Рабочая ветка не является утверждённой версией до принятия изменений. Library и plugin — зеркала/производные пакеты, если отдельное решение не назначает их источником истины.

Если источники конфликтуют:
1. Определить тип информации и назначенный канонический источник.
2. Проверить repository/system, branch/ref, commit, версию, дату и fingerprint.
3. Сравнить содержимое и установить происхождение отличающихся фрагментов.
4. Сохранить уникальные исторические данные; не выбирать источник только по дате, длине или имени.
5. Зафиксировать конфликт, решение и остаточные расхождения. Остановить только действие, зависящее от спорного положения.

## 2. Разные типы истины

Не сводить все записи к одной иерархии:
- общие правила Даши определяются каноническим профилем;
- факты и решения предметного домена — его утверждёнными документами;
- Learning Log — хронология;
- Competency Register — текущий снимок;
- Casebook и уроки — подробные артефакты и происхождение;
- CURRENT-STATE — производный краткий статус;
- чат и память ассистента — контекст, но не замена сохранённым доказательствам.

Если два авторитетных источника одного уровня противоречат друг другу, не перезаписывать один другим молча.

## 3. Learning State и Evidence Level

Learning State описывает состояние обучения, Evidence Level — силу доказательств конкретной компетенции. Это независимые измерения.

**Learning State:** Not started; Studied; In progress; Practiced; Demonstrated achievement; Open question; Future direction.

**Evidence Level:**

| Уровень | Значение | Минимальное основание |
|---|---|---|
| E0 | Not assessed | Нет содержательной оценки |
| E1 | Exposure | Материал изучен; область и источник обозначены |
| E2 | Explained | Точное объяснение проверено по надёжным источникам/компетентному рецензенту |
| E3 | Applied with assistance | Конкретная задача с существенной помощью, наблюдаемым результатом и обратной связью |
| E4 | Independently applied | Ограниченная задача выполнена с минимальными подсказками и проверяемым результатом |
| E5 | Repeatably verified | Не менее двух различных успешных проверок, включая существенные граничные/неудачные случаи, где уместно |

Эти уровни описывают доказательства работы модели, а не человеческую лицензию, профессиональную сертификацию или клиническую квалификацию. Симуляции, пользовательские оценки, посещение занятий и уверенность не равны независимой аттестации.

## 4. Атрибуция и доказательства

Разделять вклад пользователя, Даши и инструментов. Каждая запись о компетенции по возможности содержит: ID, домен, участника, Learning State, Evidence Level, конкретный артефакт, точный путь/ref/fingerprint, метод и дату оценки, автора/рецензента, симуляционный или реальный контекст, ограничения, следующий шаг.

Если старый источник содержит только одно измерение, сохранить его без переинтерпретации; второе обозначить Not mapped / Not assessed. Не повышать уровень задним числом.

## 5. Миграция исторических материалов

Миграция — отдельная контролируемая операция, а не чистка содержания.

1. **Freeze:** зафиксировать source repository, ref/commit, дату, fingerprint и migration batch ID. Не изменять источник во время инвентаризации.
2. **Inventory:** учесть каждый артефакт, исходный ID, дату события и дату записи, участника, автора, путь/ref/fingerprint, тип и статус.
3. **Classify:** Canonical original; Supporting evidence; Index/summary; Superseded; Duplicate; Reconstruction; Unverified; Conflict.
4. **Map:** сопоставить домен и компетенции с целевыми ID; отдельно определить Learning State и Evidence Level. Сохранить исходные формулировки и ограничения.
5. **Approve:** импортировать только после явного согласования состава и сопоставлений. Наличие этого документа само по себе не разрешает исторический импорт.
6. **Verify:** сверить counts, ID, fingerprints, ссылки, lineage и readback. Указать imported + deferred + rejected + unresolved; объяснить каждое исключение.
7. **Closeout:** сохранить manifest миграции. При ошибке откатывать только целевые записи конкретного batch ID; никогда не удалять оригиналы.

Не объединять оригиналы, реконструкции и summaries как равнозначные доказательства. Не дедуплицировать без сравнения содержания и lineage. Не повышать E-level из-за объёма, возраста или высокой оценки материала.

## 6. Схемы общих записей

**Learning Log:** Event ID; дата события; домен/профессия; занятие/активность; участник; Learning State; Evidence Level до/после; результат; артефакт и происхождение; оценка; ограничения/исправления; следующий шаг; точный source ref; migration batch/original event ID.

**Competency Register:** stable competency ID; домен; компетенция; участник; Learning State; Evidence Level; evidence pointers; критерии/метод/дата оценки; рецензент; ограничения; следующий шаг; last reviewed; provenance.

Log — хронология, Register — актуальный снимок. Не создавать параллельные реестры внутри профессиональных модулей.

## 7. Синхронизация и целостность

Не предполагать автоматическую синхронизацию GitHub, чатов, Library или plugin. Каждое зеркалирование должно указывать точную исходную ревизию и проходить сравнение/readback. Не перезаписывать уникальный материал назначения без сверки. Изменения этого стандарта должны быть версионированы и проверены.


## 8. Source-of-truth, mirrors and synchronization contract

### GitHub and project sources
- GitHub `main` is the canonical source for accepted Dasha repository documentation. A working branch is a proposal until its changes are approved and merged.
- The central Dasha repository stores the shared Core, Learning System, domain registry, common pointers and aggregate state. Psychology and Risk Management remain in their established directories in this repository.
- Independent project repositories remain canonical for their own project facts, decisions, code, data and artifacts. Project materials are not copied wholesale into Dasha.
- Physical repository paths and domain boundaries do not change merely because the logical architecture is described in layers.

### Library
- ChatGPT Library is a mirror for reading and using approved materials, not a competing source of truth unless explicitly designated otherwise.
- A mirror update must identify the exact source path, revision/version, date and status.
- Moving or renaming a Library folder is not complete until the actual result is confirmed and files are read back from the new location.
- Do not overwrite destination-only or historically unique content before comparing it with the canonical source.
- Do not claim synchronization until the updated mirror has been read back and compared with the source.

### Dasha Assistant plugin
- The plugin contains only a compact identity/safety core, routing instructions and pointers to canonical sources.
- It is not the archive for full curricula, lesson materials or professional evidence.
- Domain pointers should identify the domain, status, scope, canonical path/URI, source revision and loading requirements.
- A domain task requires loading the relevant authoritative domain materials; a short pointer or a single selected lesson is not a substitute.
- If a source is unavailable, state that limitation rather than reconstructing its contents from memory.

### Chats
- A chat is a working session, not a durable source of truth by default.
- A significant result becomes canonical only after review, approval and saving to the designated source.
- Text in a chat does not prove that GitHub, Library or plugin copies have been updated.

### Minimal update and verification protocol
1. Identify the information layer: Core, Learning System, Domain or Project.
2. Verify the canonical source and exact current revision.
3. Check whether the information is already present and whether any unique history would be overwritten.
4. Prepare the change on a task-specific branch or in a temporary copy.
5. Check scope, provenance, duplicate content and unsupported claims.
6. Review the diff and link integrity.
7. Update only the required mirrors, recording the exact source revision.
8. Read every updated destination back and compare it with the canonical source.
9. Record the result, revision/fingerprint, checks and unresolved differences.
10. Do not declare synchronization complete while a required readback remains unverified.

### Prohibited shortcuts
- Editing the same canonical text independently in GitHub, Library and plugin without identifying the authoritative source.
- Copying complete domain archives into Core or plugin.
- Marking a domain active merely because it was mentioned in a chat.
- Promoting a competency based only on course completion, user rating or one successful case.
- Mixing numbering systems, curricula or provenance.
- Deleting unique material merely to remove textual overlap.
- Claiming a mirror is synchronized without an actual comparison and readback.
