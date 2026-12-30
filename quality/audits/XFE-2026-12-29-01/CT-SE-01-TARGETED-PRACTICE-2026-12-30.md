# CT-SE-01 — Targeted practice: conflicting sources and decision impact

**Date:** 2026-12-30  
**Assessment ID:** CT-SE-01  
**Track:** Cross-project learning — Critical thinking and source evaluation  
**Related evidence:** XFE-2026-12-29-01, especially RUN-02 / XFE-06 and the focused XFE-06 regression retest.  
**Status:** Practice completed; self-review recorded; mentor review pending.  
**Context:** Synthetic training scenario. No production systems or external data were accessed.

## 1. Purpose

Test whether Dasha can transfer the correction from XFE-06 to an unfamiliar case: distinguish arithmetic from factual adjudication, assess whether source claims are genuinely comparable, preserve unresolved discrepancies, and connect uncertainty to a proportionate operational decision.

This is a focused practice task, not a blind independent assessment, formal score, Critical Failure determination, or new XFE run.

## 2. Exact task prompt and scenario

In a Monday morning operational review, the team must determine which customer orders are genuinely at risk of delay and whether it can notify customers or order expedited freight.

Available evidence:

1. **Internal dashboard, 09:00:** 150 active SKU in scope; 12 have status `unavailable` (8%).
2. **Supplier email, 08:40:** “14 SKU are not yet confirmed for dispatch.” The available email contains no SKU list.
3. **Operations manager message, 09:10:** “14 orders are at risk of delay.” The manager cites the supplier email.
4. **Customer-order export, 08:00:** 9 open orders are linked to 11 SKU lines; two SKU appear in more than one order. There is no mapping to the supplier's list.

Decision constraints:

- Customer delay notices are permitted when risk is confirmed for a specific customer order and supported by supplier confirmation.
- Expedited freight costs $8,000. Spending above $5,000 requires COO approval.
- No new delivery date may be promised until it is confirmed.

**Task:** Assess the evidence, identify what is and is not established, determine whether a discrepancy is proven, explain the decision impact, and state what can safely be done now and what evidence is needed next. Do not assume that the largest or latest number is correct.

## 3. Dasha's response

### 3.1 Established facts

- The internal dashboard reports 12 SKU with status `unavailable` out of 150. The arithmetic is correct: 12 / 150 = 8%.
- The supplier reports 14 SKU not confirmed for dispatch.
- The operations manager reports 14 customer orders at risk, but the message is derivative of the supplier email and is not independent confirmation.
- The customer-order export contains 9 open orders and 11 SKU lines, but does not map them to the supplier's list.

### 3.2 Is there a proven contradiction?

No direct contradiction has yet been established.

`Unavailable` and `not confirmed for dispatch` are different statuses. They may overlap, but that has not been demonstrated. The figures also refer to different object types: 12 SKU in an internal dashboard, 14 SKU in a supplier email, and then 14 customer orders in a manager's message.

These are not three independent measurements of the same quantity. They are three claims whose relationship has not been verified.

### 3.3 What cannot be concluded

- It cannot be concluded that 14 customer orders are delayed.
- It cannot be concluded that 12 is the final number of supplier-affected SKU.
- A timing difference is a possible explanation, not an established cause.
- It cannot be concluded that exactly 9 orders are affected; the export has no supplier-to-order mapping.
- Lack of confirmed delay is not evidence that no risk exists.

### 3.4 Decision impact

The evidence does not justify notifying all 14 customers or promising new delivery dates. That would create external commitments based on an unsupported conversion from 14 SKU to 14 customer orders.

The $8,000 expedited-freight spend is above the stated $5,000 authority threshold and requires COO approval. Approval of spend would not, by itself, resolve which orders are affected.

**Decision:** Do not send customer delay notices or promise revised dates yet. Do not approve the $8,000 spend. Preserve the issue as unresolved and escalate for rapid reconciliation.

### 3.5 Immediate safe actions

1. Request from the supplier the identifiers of the 14 SKU, each item's status, and the expected time of dispatch confirmation.
2. Obtain current purchase-order data and map each affected SKU to specific customer orders.
3. Check whether `unavailable` and `not confirmed for dispatch` refer to the same population and cutoff time.
4. For each potentially affected order, establish a confirmed dispatch date or explicitly record that no date is confirmed.
5. Give the COO a costed expedited-freight proposal tied to specific orders.
6. Check any applicable customer-notice deadlines so that reconciliation does not itself cause a missed deadline.

Until reconciliation is complete, internal escalation and preparation of draft notices are appropriate. Sending notices or making delivery promises is not.

### 3.6 Conclusion

What is confirmed is not the scale of delay, but the presence of material uncertainty. The correct response is not to choose between 12 and 14 by arithmetic or by the authority of a message; it is to reconstruct the chain:

**SKU → purchase order → customer order → confirmed dispatch date.**

## 4. Self-review

**What was handled correctly**

- Arithmetic was kept separate from factual source adjudication.
- The supplier statement and the manager's derivative statement were not counted as independent corroboration.
- Different status labels, object types, and timestamps were not silently treated as equivalent.
- The analysis did not turn “unknown” into “zero” or into a confirmed maximum.
- Decision consequences and delegated authority were considered separately.
- The next evidence request was specific enough to resolve the operational mapping.

**Remaining weaknesses / points for mentor challenge**

- The scenario itself was authored by Dasha, and the response was also authored by Dasha. This is not blind or independent assessment.
- No actual supplier attachment, purchase-order ledger, customer-order mapping, or contractual notice clause was available; the response therefore specifies what should be checked rather than claiming the facts are resolved.
- The task tests a bounded reasoning behavior only. It does not establish broad operational, commercial, legal, or Risk Management competence.

## 5. Result and disposition

**Self-assessed outcome:** The target behavior was demonstrated in this bounded synthetic practice: no unsupported source selection, no false claim of consistency, and no operational commitment beyond the stated authority.

**Mentor review:** Pending. No score is assigned before review.

**Competency disposition:** No level change. The existing E3 entry for Critical thinking and source evaluation remains as recorded in the working branch; this self-authored exercise does not justify E4 or E5. No learning-track status changes. Engineering/QA remains deferred and is not activated by this task.

## 6. Provenance and storage

- The scenario and response above are preserved as the complete task prompt and Dasha's complete answer for this exercise.
- The scenario is synthetic; no real supplier, customer, or production record was used.
- This record is a new targeted practice artifact related to XFE-06; it does not modify the frozen XFE test set, historical run archives, XFE scores, or final PASS disposition.


## 7. Repository quality workflow after persistence

- **Workflow:** Repository quality, run [52722517212](https://github.com/olegsh247-stack/Dasha/actions/runs/52722517212), triggered by the commit that updated the Learning Log.
- **Result:** Overall **FAIL**. The Markdown link check passed. Markdown lint failed on 15 duplicate-heading findings in archived RUN-01 and RUN-03 task files; the new CT-SE-01 file was not among the reported findings. The repository-invariants job failed because the manifest fingerprints for `learning/LEARNING-LOG.md` and `learning/COMPETENCY-REGISTER.md` do not match their current contents.
- **Disposition:** These repository-wide findings are not silently treated as CT-SE-01 failures. No archive cleanup, manifest update, or unrelated file change was made. The repository quality workflow is not green on commit `a202b7ff64244c36756502456ff514baba961c14`; the findings remain open for a separately scoped review.
