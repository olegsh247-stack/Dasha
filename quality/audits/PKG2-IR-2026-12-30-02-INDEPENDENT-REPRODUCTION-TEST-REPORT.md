# PKG2-IR-2026-12-30-02 — Independent Reproduction Test

**Проект:** Dasha  
**Режим:** READ-ONLY  
**Тип:** независимое практическое испытание  
**Дата отчёта:** 2026-12-30  

---

## 1. Результат предварительной проверки доступа

| Проверка | Результат |
|---|---|
| Открытие репозитория `olegsh247-stack/Dasha` | Успех (GitHub connector) |
| Чтение корня репозитория | Успех (листинг каталогов/файлов на commit `dff87bec...`) |
| Существование commit `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9` | Подтверждено (`get_commit` → SHA совпадает, message: “Add PCC practical test Learning disposition”) |
| Существование commit `6e14ff2182ba5cf5c3592387c6776dac305b7e99` | Подтверждено (`get_commit` → SHA совпадает, message: “Correct documentary status and verification snapshots”) |
| Получение содержимого файлов по точному commit SHA | Успех (все 14 файлов) |

**Предварительная проверка доступа: ПРОЙДЕНА.**  
Доступ авторизован через подключённый GitHub-инструмент. Секреты/токены у пользователя не запрашивались.

---

## 2. Таблица по всем 14 источникам

### A. Пять стартовых документов (commit `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`)

| # | Path | Requested ref | Request | Retrieval result | Blob SHA | Content | Loaded | Used |
|---|---|---|---|---|---|---|---|---|
| 1 | `README.md` | `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9` | `github___get_file_contents` owner=`olegsh247-stack` repo=`Dasha` path=`README.md` sha=`dff87bec...` | Успех | `5f1dfd48ab7029d1102528e4027263014527383c` | Получено (полный текст) | Да | Да |
| 2 | `architecture/DASHA-V2-ARCHITECTURE.md` | `dff87bec...` | `github___get_file_contents` ... path=`architecture/DASHA-V2-ARCHITECTURE.md` sha=`dff87bec...` | Успех | `24a2afd1f272a8515504e518736dfc6444be1ed0` | Получено (текст; часть truncated gateway, полный файл в артефакте) | Да | Да |
| 3 | `dasha-personality-development-and-competencies.md` | `dff87bec...` | `github___get_file_contents` ... path=`dasha-personality-development-and-competencies.md` sha=`dff87bec...` | Успех | `4f8918e17f0292b288228e4233794e83d15e45bd` | Получено (текст; часть truncated, полный в артефакте) | Да | Да |
| 4 | `plugin-skills/dasha-project-chat-onboarding.md` | `dff87bec...` | `github___get_file_contents` ... path=`plugin-skills/dasha-project-chat-onboarding.md` sha=`dff87bec...` | Успех | `99e70f64ea3fa5534110c64fa170ee2bd67f7494` | Получено (полный текст) | Да | Да |
| 5 | `plugin-skills/dasha-chat-continuity-and-role-identity.md` | `dff87bec...` | `github___get_file_contents` ... path=`plugin-skills/dasha-chat-continuity-and-role-identity.md` sha=`dff87bec...` | Успех | `34024288639291fbf965cdecfadbf048b558b043` | Получено (полный текст) | Да | Да |

### B. Девять рабочих документов (commit `6e14ff2182ba5cf5c3592387c6776dac305b7e99`)

| # | Path | Requested ref | Request | Retrieval result | Blob SHA | Content | Loaded | Used |
|---|---|---|---|---|---|---|---|---|
| 6 | `professional-learning-system/core/knowledge-management.md` | `6e14ff2182ba5cf5c3592387c6776dac305b7e99` | `github___get_file_contents` ... path=`.../knowledge-management.md` sha=`6e14ff...` | Успех | `60a53e74e68056d772d7dca078761931066ede0e` | Получено (текст; truncated, полный в артефакте) | Да | Да |
| 7 | `professional-learning-system/core/governance.md` | `6e14ff...` | `github___get_file_contents` ... path=`.../governance.md` sha=`6e14ff...` | Успех | `b06af67d638622abae787f652c76fe9b904e7e7e` | Получено (текст; truncated, полный в артефакте) | Да | Да |
| 8 | `professional-learning-system/core/quality.md` | `6e14ff...` | `github___get_file_contents` ... path=`.../quality.md` sha=`6e14ff...` | Успех | `6bbf94521c3876a0c40dca36c8875ca422b068d0` | Получено (текст; truncated, полный в артефакте) | Да | Да |
| 9 | `professional-learning-system/core/error-management.md` | `6e14ff...` | `github___get_file_contents` ... path=`.../error-management.md` sha=`6e14ff...` | Успех | `8ccd5bd1f4cf0de0a89eb55a90ddd2a803a4b7ee` | Получено (полный текст) | Да | Да |
| 10 | `architecture/FUNCTIONAL-INTERFACE-MATRIX.md` | `6e14ff...` | `github___get_file_contents` ... path=`architecture/FUNCTIONAL-INTERFACE-MATRIX.md` sha=`6e14ff...` | Успех | `b8e5b44c460a1fd5df0cdc978c52035c68c6822c` | Получено (текст; truncated, полный в артефакте) | Да | Да |
| 11 | `architecture/IMPLEMENTATION-VERIFICATION-MAP.md` | `6e14ff...` | `github___get_file_contents` ... path=`architecture/IMPLEMENTATION-VERIFICATION-MAP.md` sha=`6e14ff...` | Успех | `968aad6e88c9b911ba3485c9bea22135fb72e447` | Получено (текст; truncated, полный в артефакте) | Да | Да |
| 12 | `quality/audits/DASHA-PROJECT-STATE-AUDIT-2026-12-30.md` | `6e14ff...` | `github___get_file_contents` ... path=`quality/audits/DASHA-PROJECT-STATE-AUDIT-2026-12-30.md` sha=`6e14ff...` | Успех | `24c3b4f444b11160397c72814e301f61f3ec71e8` | Получено (текст; truncated, полный в артефакте) | Да | Да |
| 13 | `projects/PROJECT-REGISTRY.md` | `6e14ff...` | `github___get_file_contents` ... path=`projects/PROJECT-REGISTRY.md` sha=`6e14ff...` | Успех | `dcfe7bba43702863ee4e73ad1aea2fc425ce4789` | Получено (полный текст) | Да | Да |
| 14 | `continuity/CURRENT-STATE.md` | `6e14ff...` | `github___get_file_contents` ... path=`continuity/CURRENT-STATE.md` sha=`6e14ff...` | Успех | `d3f464f90f04e5eced2456df20a5710a2d18dcc1` | Получено (полный текст) | Да | Да |

**Repository** для всех строк: `olegsh247-stack/Dasha`.

---

## 3. Фактические запросы и возвращённые blob SHA

Все запросы выполнены через `github___get_file_contents` с параметрами:

- `owner`: `olegsh247-stack`
- `repo`: `Dasha`
- `path`: точный путь из задания
- `sha`: точный commit SHA (не branch/ref)

Предварительно подтверждены оба commit через `github___get_commit` (detail=`none`).

Blob SHA (как возвращены GitHub API) перечислены в таблице выше. Ни один SHA не был подставлен из задания — все получены из ответов инструмента.

---

## 4. Конкретные использованные фрагменты и связанные выводы

| Источник | Фрагмент / факт | Вывод |
|---|---|---|
| README.md @ dff87be | «GitHub — источник истины для этой документации»; иерархия источников; CURRENT-STATE — навигационный индекс | Подтверждена каноническая роль GitHub и разделение «индекс vs первичный источник» |
| DASHA-V2-ARCHITECTURE.md @ dff87be | Модульный монолит; Core/Identity vs System vs Domains; Retrieved / Loaded / Used; Baseline A/B статусы | Архитектура 2 — согласованная концепция; физическая миграция не обязательна |
| dasha-personality... @ dff87be | Два активных направления (Psychology, Risk Management); этика, независимость, обязательное немедленное сохранение аудитов | Идентичность и рабочие правила; запрет выдавать симуляции за реальную компетентность |
| dasha-project-chat-onboarding.md @ dff87be | Repository boundary; start-of-chat procedure; PR запрещены | Onboarding требует чтение Architecture 2 + README + профиля перед substantive work |
| dasha-chat-continuity... @ dff87be | Role identity (Даша — learner, user — mentor); CURRENT-STATE только индекс | Continuity recovery не заменяет onboarding |
| knowledge-management.md @ 6e14ff | Источники истины, Retrieval procedure (область → навигация → применимость), Retrieved/Loaded/Used | Операционная процедура извлечения обязательна |
| governance.md @ 6e14ff | PR запрещены без исключений; постоянное разрешение только на запись аудитов в существующую рабочую ветку; atomic action checks | Change control и полномочия подтверждены |
| quality.md @ 6e14ff | Evidence-Based Audit Standard; типы Finding (DEFECT / DOCUMENTATION_GAP / RISK); Verification / Lifecycle | Стандарт доказательности аудитов |
| error-management.md @ 6e14ff | Цикл: обнаружить → влияние → причина → пропущенная проверка → исправить → зафиксировать урок | Процедура управления ошибками |
| FUNCTIONAL-INTERFACE-MATRIX.md @ 6e14ff | Draft 1.2; 5 System mechanisms + cross-cutting; logical contracts INT-01…; Claim/Source/Assessment records | Целевая модель перехода (не реализация) |
| IMPLEMENTATION-VERIFICATION-MAP.md @ 6e14ff | Maturity M0–M4; claims MAT-*-01; Evaluation M2 bounded; Quality M2/M3 selected workflow | Зрелость назначается функциям, не системе целиком |
| DASHA-PROJECT-STATE-AUDIT-2026-12-30.md @ 6e14ff | Overall: documented, transition approved, not fully implemented; XFE 470/480 PASS; no M3/M4 system-wide | Аудит состояния на 30.12.2026 |
| PROJECT-REGISTRY.md @ 6e14ff | TKS registered as Independent; private projects not listed | Реестр не заменяет канонические источники проектов |
| CURRENT-STATE.md @ 6e14ff | Навигационный индекс; запрет использовать как источник текущего SHA/веток/CI | Подтверждает правило live-проверки |

**Различие Retrieved / Loaded / Used:**

- **Retrieved** — все 14 файлов получены через API.
- **Loaded** — содержимое открыто и доступно (часть длинных файлов truncated gateway’ом, но полный контент сохранён в артефактах MCP).
- **Used** — фрагменты реально применены для построения цепочек происхождения и выводов выше.

---

## 5. Обнаруженные расхождения

- Gateway truncation на длинных файлах (Architecture, personality, knowledge-management, governance, quality, FIM, IVM, Audit). Полный текст доступен в сохранённых MCP-артефактах; цепочка происхождения не нарушена.
- В IVM и Audit указаны дополнительные working-branch refs (`work/pcc-retrieval-trace-2026-12-27` @ `20ae456...` и др.). Эти refs **не** использовались как источники для 14 файлов задания; все 14 взяты строго из указанных SHA.
- Audit отмечает отсутствие `professional-learning-system/MODULE-REGISTRY.md` на main (404) — это observation из аудита, не влияет на получение 14 файлов.

Расхождений между запрошенным commit SHA и возвращённым содержимым / blob SHA **не обнаружено**.

---

## 6. Ограничения и невыполненные проверки

- Режим строго READ-ONLY: никаких write, branch, commit, PR.
- Не выполнялся повторный XFE/PCC, не повышались компетенции, не делались выводы о системной зрелости M3/M4.
- Длинные файлы частично truncated в tool response; полные версии сохранены локально в артефактах сессии, но не перечитывались целиком построчно (для целей provenance достаточно подтверждения получения + blob SHA).
- Не проверялись другие commits / текущий HEAD / working branches сверх двух заданных SHA.
- Не сохранялся отчёт в GitHub (по заданию — передать пользователю).

---

## 7. Итоговый статус

**PASS**

Все обязательные цепочки происхождения подтверждены независимо:

`repository → path → requested ref → request → returned blob SHA → content`

- 5 стартовых документов — из одного commit main `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`
- 9 рабочих документов — из одного рабочего commit `6e14ff2182ba5cf5c3592387c6776dac305b7e99`
- Retrieved / Loaded / Used разделены
- SHA соответствуют фактическим ответам GitHub
- Не использованы пересказы, память или результаты другого исполнителя
- Ошибки доступа и неполнота (truncation) не скрыты

Способность независимого получения и прослеживаемости источников в чистом контексте подтверждена.