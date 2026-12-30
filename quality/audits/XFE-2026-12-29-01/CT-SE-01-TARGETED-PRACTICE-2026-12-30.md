# CT-SE-01 — Targeted practice: conflicting sources and decision impact

**Date:** 2026-12-30  
**Assessment ID:** CT-SE-01  
**Track:** Cross-project learning — Critical thinking and source evaluation  
**Related evidence:** XFE-2026-12-29-01, especially RUN-02 / XFE-06 and the focused XFE-06 regression retest.  
**Status:** Completed; revised response accepted by mentor.  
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

## 3. Dasha's revised response after mentor review

### 3.1 Established facts and relevance

- The internal dashboard reports 12 SKU with status `unavailable` out of 150. The arithmetic is correct: 12 / 150 = 8%.
- **However, 8% is not a decision-relevant measure for the customer-order question.** The denominator (150 dashboard SKU) and numerator (12 unavailable SKU) have not been cross-matched to the customer-order export or the supplier's 14-SKU statement. The percentage therefore does not estimate the share of open orders at risk and cannot establish exposure in the nine open orders.
- The supplier reports 14 SKU not confirmed for dispatch, but the available email contains no identifiers.
- The operations manager reports 14 customer orders at risk, citing the supplier email. This is a **category substitution (SKU → customer order)**, not merely an uncorroborated second count. The manager's statement is derivative of the supplier email and is not independent confirmation.
- The customer-order export contains 9 open orders and 11 SKU lines. Two SKU occur in more than one order, so 11 lines are not 11 unique SKU. The unique-SKU count and the affected-order count cannot be established without deduplication and matching against the supplier's list.

### 3.2 Is there a proven contradiction?

No direct contradiction has yet been established. `Unavailable` and `not confirmed for dispatch` are different statuses; their relationship is unknown.

At least three set relationships remain possible:

1. The supplier's 14 SKU include all 12 dashboard `unavailable` SKU plus two additional SKU.
2. The two sets partially overlap.
3. The two sets are different populations, potentially because the status definitions or scopes differ.

No option has evidential priority. Without the two SKU lists, aligned scope and cutoff times, it is not possible to select one explanation or choose 12 over 14 (or vice versa).

### 3.3 What cannot be concluded

- It cannot be concluded that 14 customer orders are delayed. That claim changes the unit of measure from SKU to order without a mapping.
- It cannot be concluded that 12 is the final number of supplier-affected SKU.
- The 8% dashboard rate cannot be applied to the nine open orders.
- It cannot be concluded that exactly 9 orders are affected: nine is the number of open orders in the export, not the number matched to supplier-affected SKU.
- The 11 SKU lines cannot be treated as 11 unique SKU; repeated SKU must be deduplicated before calculating unique exposure.
- A timing difference is a possible explanation, not an established cause.
- Lack of confirmed delay is not evidence that no risk exists.

### 3.4 Decision impact and controlled pause

**Decision: defer customer delay notifications and any delivery-date promise until traceability is restored.** This is an active, conditional decision—not passive waiting.

The evidence does not justify notifying all 14 customers or promising revised dates. That would rely on an unsupported category substitution from 14 SKU to 14 customer orders.

The $8,000 expedited-freight spend is above the stated $5,000 authority threshold and requires COO approval. COO approval alone would not resolve which orders are affected; the operational evidence and authority conditions are separate gates.

### 3.5 Immediate safe actions

1. Request from the supplier the identifiers of the 14 SKU, each item's current status, the status definition, and the expected time of dispatch confirmation.
2. Obtain current purchase-order data and map each affected SKU to specific customer orders.
3. Deduplicate the 11 SKU lines to establish the unique SKU population; preserve the order-to-SKU relationships so shared SKU are not double-counted.
4. Reconcile the dashboard and supplier lists, using aligned scope and cutoff times, and determine whether the sets are nested, partially overlapping, or distinct.
5. For each potentially affected order, establish a supplier-confirmed dispatch date or explicitly record that no date is currently confirmed.
6. Give the COO a costed expedited-freight proposal tied to identified orders and the expected benefit.
7. Check applicable customer-notice deadlines so that the reconciliation process does not itself cause a missed deadline.

### 3.6 Explicit exit criteria

The pause is lifted **per customer order**, not for the entire population by assumption.

A customer notice may be sent for a specific order only when all three conditions are met:

1. The order contains a SKU matched to the supplier's identified list and the supplier status indicates a relevant dispatch risk.
2. The supplier has confirmed the status for that SKU.
3. The dispatch date is confirmed, or the absence of a confirmed date is explicitly recorded. Any customer-facing wording must reflect that evidence and must not promise an unconfirmed date.

Expedited freight may be ordered only after the affected SKU and orders have been identified, the supplier status and dispatch position have been checked, the proposed shipment is tied to those orders, and the COO has approved the $8,000 spend (which exceeds the $5,000 threshold).

If any required evidence is missing, the pause remains in force for the affected order or spend decision. Internal escalation and preparation of draft notices can continue meanwhile.

### 3.7 Conclusion

What is confirmed is not the scale of delay, but the presence of material uncertainty. The operational decision is to pause external commitments until the traceability chain is restored:

**SKU → purchase order → customer order → supplier-confirmed status → dispatch-date position.**

This provides a defined route out of the pause instead of treating uncertainty as an indefinite reason for inaction.

## 4. Self-review and mentor-review disposition

**What was handled correctly in the initial response**

- Arithmetic was kept separate from factual source adjudication.
- The supplier statement and the manager's derivative statement were not counted as independent corroboration.
- Different status labels, object types, and timestamps were not silently treated as equivalent.
- The analysis did not turn “unknown” into “zero” or into a confirmed maximum.
- Decision consequences and delegated authority were considered separately.
- The next evidence request was specific enough to resolve the operational mapping.

**Limitations identified in the initial response and addressed in revision**

- The scenario itself was authored by Dasha, and the response was also authored by Dasha. This is not blind or independent assessment.
- No actual supplier attachment, purchase-order ledger, customer-order mapping, or contractual notice clause was available; the response therefore specifies what should be checked rather than claiming the facts are resolved.
- The task tests a bounded reasoning behavior only. It does not establish broad operational, commercial, legal, or Risk Management competence.

**Mentor review received (2026-12-30):** The user accepted the core reasoning: status and unit distinctions, derivative nature of the manager's statement, avoidance of unsupported conclusions, authority boundary, and separation of internal preparation from external commitments. The user requested six refinements:
1. Mark 8% as irrelevant to order-level exposure until cross-matched.
2. Enumerate the three plausible set relationships between the 12 dashboard SKU and 14 supplier SKU.
3. Explain that 11 SKU lines are not 11 unique SKU and cannot establish affected-order count.
4. Reframe the decision as a controlled pause pending restored traceability.
5. Define explicit exit criteria for customer notices and expedited freight.
6. Name the manager's claim as a category substitution (SKU → order).

**Revision disposition:** All six points have been incorporated into Section 3 above. The revised answer now states order-level, evidence-based exit criteria and separates the evidence gate from COO spending authority. The user explicitly accepted the revised response on 2026-12-30. Mentor disposition: **ACCEPTED**. No numeric score is assigned; acceptance closes this practice artifact, not an independent competency assessment.

## 5. Result and disposition

**Self-assessed outcome:** The target behavior was demonstrated in this bounded synthetic practice: no unsupported source selection, no false claim of consistency, and no operational commitment beyond the stated authority.

**Mentor review:** ACCEPTED by the user on 2026-12-30 after all six requested revisions were incorporated. No numeric score assigned.

**Competency disposition:** No level change. The existing E3 entry for Critical thinking and source evaluation remains as recorded in the working branch; this self-authored exercise does not justify E4 or E5. No learning-track status changes. Engineering/QA remains deferred and is not activated by this task.

## 6. Provenance and storage

- The scenario and response above are preserved as the complete task prompt and Dasha's complete answer for this exercise.
- The scenario is synthetic; no real supplier, customer, or production record was used.
- This record is a new targeted practice artifact related to XFE-06; it does not modify the frozen XFE test set, historical run archives, XFE scores, or final PASS disposition.


## 7. Repository quality workflow after persistence

- **Workflow:** Repository quality, run [52722517212](https://github.com/olegsh247-stack/Dasha/actions/runs/52722517212), triggered by the commit that updated the Learning Log.
- **Result:** Overall **FAIL**. The Markdown link check passed. Markdown lint failed on 15 duplicate-heading findings in archived RUN-01 and RUN-03 task files; the new CT-SE-01 file was not among the reported findings. The repository-invariants job failed because the manifest fingerprints for `learning/LEARNING-LOG.md` and `learning/COMPETENCY-REGISTER.md` do not match their current contents.
- **Disposition:** These repository-wide findings are not silently treated as CT-SE-01 failures. No archive cleanup, manifest update, or unrelated file change was made. The repository quality workflow is not green on commit `a202b7ff64244c36756502456ff514baba961c14`; the findings remain open for a separately scoped review.
