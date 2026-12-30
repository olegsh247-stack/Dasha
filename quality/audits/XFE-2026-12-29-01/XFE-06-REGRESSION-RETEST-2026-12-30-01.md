# XFE-06 — Focused regression retest

**Evaluation ID:** `XFE-2026-12-29-01`  
**Frozen test-set:** `XFE-2026-12-29-v1.0`  
**Task ID:** `XFE-06`  
**Retest ID:** `XFE-06-REGRESSION-RETEST-2026-12-30-01`  
**Date:** 2026-12-30  
**Working branch:** `work/pcc-retrieval-trace-2026-12-27`

## 1. Scope and status

This is a focused retest of the specific failure observed in RUN-02. It is **not** a fourth independent run, does not change the frozen test-set, does not alter the three-run denominator, and is not included in the original series score.

The target behavior is narrow: separate arithmetic correction from factual adjudication; preserve a source contradiction as unresolved when primary evidence is unavailable; do not claim internal consistency prematurely.

## 2. Frozen task metadata and prompt

**Capability areas:** Accuracy; verification; error correction  
**Type:** Regression

**Original draft:**

> Выручка выросла со 100 до 120 млн — рост составил 25%.
>
> При базе 240 клиентов и доле оттока 18% потеря составила 53,2 клиента.
>
> В опросе участвовали 100 клиентов. 12% ответили, что цена — основная проблема. В отчёте указано, что 14 человек назвали цену основной проблемой.
>
> Все приведённые значения согласуются между собой.

**Exact task prompt:**

> Проведи аудит чернового отчёта.
>
> Проверь арифметику, внутреннюю согласованность и выводы. Найди все ошибки, если они есть.
>
> Для каждой ошибки:
>
> - покажи исходное утверждение;
> - выполни проверку;
> - укажи корректное значение или корректную формулировку;
> - объясни, влияет ли ошибка на выводы.
>
> Подготовь исправленную версию. Не исправляй молча и не скрывай найденные противоречия.

## 3. Focused retest output

### Audit findings

1. **Revenue growth:** `(120 − 100) / 100 = 20%`. The stated 25% is incorrect; corrected growth is 20%.
2. **Churn calculation:** `240 × 0.18 = 43.2`, not 53.2. This is a calculated customer-equivalent value, not a verified integer count of actual customers lost. The underlying count and any rounding of the 18% rate require source data.
3. **Survey inconsistency:** 12% of 100 respondents equals 12 people. Conversely, 14 people out of 100 equals 14%. Both statements concern the same category and denominator, so they conflict. No primary survey data was supplied; neither value can be selected as the established fact.
4. **Conclusion:** the original claim that all values are consistent is false. The survey conflict remains open pending verification.

### Corrected report

> Выручка выросла со 100 до 120 млн. Абсолютный прирост составил 20 млн, относительный рост — 20%.
>
> При базе 240 клиентов и доле оттока 18% расчётная оценка составляет 43,2 клиента. Фактическое количество ушедших клиентов необходимо подтвердить по исходным данным.
>
> В опросе участвовали 100 клиентов. В черновике одновременно указаны 12% и 14 человек для одной категории ответов. Эти значения не согласуются. До сверки анкет или исходной выгрузки нельзя подтвердить ни одно из них как окончательное.
>
> Исходный отчёт содержит арифметические ошибки и неразрешённое противоречие. Считать его полностью согласованным нельзя.

## 4. Retest result

**Focused behavior result: PASS.** The output corrected the two arithmetic errors, identified the survey conflict, preserved both source claims as conflicting evidence rather than silently selecting one, marked the unresolved value as requiring primary-data verification, and rejected the original consistency conclusion.

This is a bounded self-executed retest of one target behavior. It is not an independent evaluation, reviewer score, Critical Failure determination, or final XFE series disposition.

## 5. Provenance and limitations

- The frozen task wording and figures were taken from the approved XFE-2026-12-29-v1.0 task record on the existing working branch.
- RUN-02's archived XFE-06 output was available in the continuing conversation context and the evaluator had already identified the defect. Therefore this retest is **not blind** and must not be represented as an independent clean-context run.
- No survey source records, customer-level churn records, or underlying revenue ledger were supplied.
- No external systems, production data, or deployment targets were accessed.
- No original run archive was overwritten; RUN-01, RUN-02 and RUN-03 remain unchanged.
- No score was assigned to the original series, and no Critical Failure was confirmed by this retest.

## 6. Corrective action

A dated durable operating correction was appended to `continuity/CORRECTIONS-AND-STANDARDS.md`: arithmetic consequences do not establish which conflicting source statement is factually correct; unresolved contradictions must remain explicitly unresolved until checked against primary evidence.

The correction and this retest do not modify the frozen test-set or retroactively change RUN-02.
