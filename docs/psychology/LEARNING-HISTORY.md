# Dasha — Psychology Learning and Evidence History

**Version:** 5.3 — domain-specific history  
**Purpose:** Canonical historical record of the Psychology domain: curriculum, lessons, practices, user corrections, source provenance, learning outcomes, and evidence. It preserves recorded learning dates and later archive/recovery events; entries are not assumed to be strictly sortable by one date when those dates describe different events.

**Reconciliation note (2026-11-05):** Version 3.5 retains the Library-only learning records and prior GitHub reconciliation, and adds the five verified 2026-11-05 тематическая часть ситуационного мышления Модуля 2 archive entries for situational-thinking Lessons 9–13. GitHub contains all 13 full original lesson files; the Library currently holds standalone full-text copies of Lessons 9, 11, and 13, while the other source files remain linked to GitHub pending file-by-file import. No competency level was changed by this consolidation.



**Chronology and archive-date rule (2026-11-24):** Dates in entry headings are retained as originally recorded learning/event dates. A later date in the body may describe when a full source was supplied, restored, or archived. These are different events and must not be silently substituted for one another. Where the source does not establish both dates, preserve the known date and state the uncertainty; do not reorder or red-date an entry merely to make the file appear strictly chronological.

## Current curriculum classification — approved 2026-11-21

- **Модуль 1:** four lessons — М01-01…М01-04. The complete user-supplied source contains these four lessons and their exercises; it is not a fifth lesson.
- **Модуль 2:** one 19-lesson sequence — М02-01…М02-06 are psychodynamics; М02-07…М02-19 are situational thinking (тематическая часть ситуационного мышления, 13 уроков).
- **Модуль 3:** 33 motivational-interviewing sessions — М03-01…М03-33. М03-01…М03-33 are the only identifiers used for these sessions.
- **Investment-environment psychology:** a separate sequence, not included in Modules 1–3 and not assigned М01/М02/М03 identifiers.

All lesson records use the current М01-YY, М02-YY, and М03-YY identifiers. Historical events remain in chronological order, while their references and links use the current classification and file paths.

## Current archive status — verified snapshot (2026-11-13)

**Актуализация классификации (2026-11-23):** Все ссылки, обозначения занятий и целевые пути в этом документе приведены к действующей системе М01-YY, М02-YY и М03-YY. Историческая хронология ниже сохраняет даты и содержание учебных событий, но не использует прежние названия модулей или идентификаторы.

- **Модуль 1:** четыре урока М01-01…М01-04 представлены отдельными файлами в GitHub. Историческая запись описывает единый пользовательский оригинал объёмом 518 строк, включавший эти четыре урока и упражнения, а не пятый урок. Однако отдельный файл-оригинал на 518 строк отсутствует в текущем дереве GitHub; его сохранность как самостоятельного файла здесь не подтверждена. Предыдущая сверка Library описывала одну исправленную копию и две старые копии; текущее состояние Library в рамках этого аудита не проверялось.
- **Модуль 2:** шесть полных пользовательских оригиналов представлены в GitHub файлами М02-01…М02-06. Lesson 6 was supplied twice with identical content and is stored once. Состояние зеркала Library в этом аудите не проверялось.
- **тематическая часть ситуационного мышления Модуля 2:** все тринадцать полных пользовательских оригиналов сохранены в GitHub в `docs/psychology/modules/M02/` как М02-07…М02-19. В прежних записях они описывались как отдельный тематический блок; в текущей классификации GitHub это часть Модуля 2, а не отдельный каталог. Бывший реконструированный файл практики с четырьмя диалогами удалён из самостоятельного архива; ST-02 остаётся дополнительным кейсом, а не нумерованным уроком.
- **Модуль 3:** М03-01…М03-33 is complete. One full user-supplied original per session is preserved in `main` under `docs/psychology/modules/M03/`; identified short/reconstructed standalone duplicates have been removed. М03-33 is present and was read back exactly. Earlier comparison recorded a Markdown table-boundary formatting difference in М03-05 without substantive text loss and a different Library filename for М03-31 with matching body. Current Library state was not rechecked.
- **Investment-environment psychology:** the learning history covers the introductory stage and Lessons 2–12, followed by Integration Practice 1. Standalone GitHub files exist for Lessons 8–12 and Integration Practice 1. Lessons 8–10 preserve supplied teaching material, but their case/dialogue portions are fictional or reconstructed teaching simulations, not real-client transcripts. **Lesson 11 provenance is unconfirmed**; **Lesson 12 is a reconstructed archival edition, not a verbatim transcript**. The introductory stage and Lessons 2–7 have no standalone full-source files. Lesson 4's complete original was supplied in chat on 2026-11-04, but no standalone source file is present; do not reconstruct it. Investment-psychology Library mirrors are absent.
- **Learning and competency records:** this file preserves all 87 historical Psychology entries from Learning Log v5.2. The Psychology Competency Register is v3.3. User ratings and simulated practice are qualitative learning evidence, not independent supervision, clinical qualification, real-client outcomes, or automatic competency promotion.

**Archive rule:** a file's presence does not prove verbatim provenance. Preserve the distinction between complete user-supplied originals, reconstructed archival editions, simulations, case summaries, and missing source text. Never fill a source gap by invention.

**Migration note (2026-11-12; extraction completed 2026-11-13):** The complete 87-entry Psychology history from Learning Log v5.2 was transferred here without dropping lesson records, source notes, user corrections, or evidence limitations. PR #21 selectively added this history to `main`; PR #18 was closed without merge. The cross-domain log at `docs/learning/LEARNING-LOG.md` now points to this file and retains non-Psychology cross-domain records. This file is the sole canonical Psychology chronology.

## Recording rules

- Record only meaningful learning, not every fact mentioned or every task completed.
- One entry should describe one learning outcome or one material correction.
- Keep project implementation details in the project's own documentation; link or identify the project evidence here.
- Distinguish what Dasha did from what the user, another person, or an external tool did.
- State exactly what was checked. A passing build, for example, does not prove architecture mastery.
- A failed attempt can be valuable learning evidence; do not hide it.
- Update the Competency Register only when the evidence justifies a level change.
- Do not duplicate long project reports here.
- For the user's investment-environment psychology lesson sequence, the user has explicitly authorized a **10/10 user-feedback rating for every completed lesson in this sequence, including future lessons, unless the user changes this instruction**. Apply consistently to the opening orientation and numbered lessons. This is qualitative user feedback, not independent expert assessment or competency evidence. Normalize accidental `100/100` notation in these lesson/dialogue records to `10/10` without changing the underlying rating.

## Entry format

### YYYY-MM-DD — Short learning outcome

- **Project/chat:**
- **Competency:**
- **Question or task:**
- **Sources/material reviewed:**
- **Dasha's actual contribution:**
- **Result/artifact:**
- **Verification:**
- **What was learned:**
- **Limitations / unresolved questions:**
- **Evidence level before → after:**
- **Project evidence pointer:**
- **Register updated:** Yes / No

---

## Entries

### 2026-11-02 — Модуль 1: active listening, reflection, resistance, and control practice

- **Project/chat:** Dasha — professional development; Модуль 1. The source material was supplied again by the user on 2026-11-04 for archive reconciliation.
- **Source material:** The complete original contains four lessons, embedded exercises, and a final control practice. The source content is retained without using superseded module labels.

- **Competency:** Active listening; distinction between reported facts, emotional context, personal meaning, and contextual factors; reflective listening; clarification; summarizing; recognition of resistance without treating disagreement as resistance; non-confrontational challenge; preliminary hypothesis testing; separation of psychological and organizational explanations.
- **Question or task:** Learn to understand the speaker without filling gaps with assumptions or rushing to psychological conclusions. Practice listening to a company owner concerned about delegation; reflect emotion and possible meaning after a documented delegation failure; analyze a managing partner's expectations of employee initiative; work with disagreement and possible resistance; complete a control simulation involving an investment-company owner and the relationship between responsibility, authority, intervention, and managerial control.
- **Sources/material reviewed:** User-supplied file “Вставленный текст(1).txt” (518 lines; supplied 2026-11-04), containing the original Модуль 1 teaching material and simulated exercises. The source itself cites OARS and several secondary/educational resources, but this archive entry does not claim an independent audit of those citations or a fresh systematic literature review.
- **Dasha's actual contribution:** The source records Dasha's explanations, proposed responses, practical exercises, simulated dialogue, preliminary hypotheses, self-assessment, and final professional conclusion. In the final control case, Dasha explored a budget error, the financial director's access to information and authority, a commercial director's reversed decision, the owner's response to disagreement, and the resulting pattern of employee dependence on approval. Dasha retained competing explanations, including capability gaps, unclear organizational authority, and legitimate centralized risk controls.
- **Result/artifact:** The source contains four titled lessons (Lessons 1–4), embedded practical exercises, and one final control practice. The final control practice includes a preliminary conclusion, alternative explanations, verification needs, and Dasha's self-ratings: active listening 4/5; clarification 4/5; working with contradictions 4/5; non-confrontational challenge 4/5; working with resistance 4/5; hypothesis checking 3/5; professional closure 4/5. These are Dasha's self-ratings, not the user's rating. The existing archive separately records a 5/5 user review of the Модуль 1 control practice; that feedback is qualitative and is not an independent or standardized professional examination.
- **Verification:** The source was checked for preservation of the four lessons, separation of lesson/case/exercise/control-practice types, and explicit limits on conclusions.
- **What was learned:** (1) Record what the person actually said before interpreting it. (2) Treat emotion and personal meaning as hypotheses to be checked, not facts to assign. (3) A real performance or system failure must not be psychologized away. (4) Distinguish resistance from justified disagreement or missing information. (5) Establish actual authority and accountability before attributing a problem to personality. (6) Retain competing explanations and identify what evidence would distinguish them. (7) Do not turn embedded exercises or standalone cases into numbered lessons.
- **Limitations / unresolved questions:** All client interactions in this material are simulations. The source does not establish real-client outcomes, independent expert review, MI fidelity, clinical competence, licensed practice, or repeatable mastery. Individual dates for the component lessons are not stated in the supplied file. The cited listening resources have not been independently revalidated as part of this archive update.
- **Evidence level before → after:** No new level change from this source reconciliation. The existing narrow E3 entries for active listening/professional conversation and handling resistance/non-confrontational challenge remain limited to user-reviewed simulated practice; no broader psychology or clinical competency is promoted.
- **Project evidence pointer:** Dasha conversation dated 2026-11-02; user-supplied source file “Вставленный текст(1).txt”, supplied 2026-11-04; Модуль 1 source material.
- **Register updated:** No — this update corrects source attribution and archive structure; it does not add a new competency demonstration or justify a level change.


### 2026-11-03 — Investment-environment psychology: applied advisory simulations

- **Project/chat:** Dasha — professional development; investment-environment learning block, lessons 1–10.
- **Competency:** Understanding investment roles and decision processes; psychological analysis of authority, status, money, professional identity, shame, guilt, envy, rivalry, hidden influence, and organizational conflict.
- **Question or task:** Build a practical understanding of the investment environment and demonstrate how a psychological adviser can work with valuable employees and senior investment professionals facing personal crises, performance deterioration, status threats, rivalry, and suspected covert influence.
- **Sources/material reviewed:** The agreed professional-development framework and established conceptual knowledge used in the lessons. No new external literature review or source audit is claimed in this entry.
- **Dasha's actual contribution:** Delivered ten structured lessons and independently constructed simulated cases. Conducted complete advisory dialogues, distinguished organizational facts from psychological hypotheses, developed competing explanations, identified information requiring verification, and proposed proportionate individual and organizational interventions. In the employee-crisis case, maintained confidentiality boundaries, avoided turning family disclosures into corporate reporting, and identified when referral to a qualified health professional may be appropriate. In the hidden-influence case, did not treat suspicion as proof and proposed documentable process checks rather than retaliatory tactics.
- **Result/artifact:** Ten lessons completed, including full simulated consultations on authority and influence, investment decision-making, investment committees, money and wealth, power and status, narcissistic mechanisms, shame and status threat, employee recovery after personal crisis, envy and rivalry, and manipulation/hidden influence. The user gave repeated maximum qualitative ratings across lessons 1–10. Lesson 11 received a separate 10/10 rating; these are qualitative feedback, not independent expert review.
- **Verification:** Reviewed each case for sequence, separation of facts and hypotheses, competing explanations, professional boundaries, and avoidance of premature diagnosis. User feedback was positive. No independent expert assessment or real-client outcome is available.
- **What was learned:** Establish roles, powers, and decision rights before psychologizing conflict; separate financial/investment judgments from psychological analysis; treat personal crisis with dignity while protecting organizational risk; distinguish shame, guilt, envy, status threat, ordinary competition, and manipulation; investigate information flows and documented actions before attributing covert intent; recommend transparent organizational controls instead of counter-manipulation.
- **Limitations / unresolved questions:** All cases were simulated. The lessons relied on existing model knowledge and the agreed framework, not a fresh systematic review of primary research. They do not establish clinical competence, licensed practice, independent advisory competence, or repeatable mastery in real organizations.
- **Evidence level before → after:** E0 → E3 (Applied with assistance) for the narrowly scoped competency of investment and financial behaviour psychology, limited to simulated advisory case formulation. No level change for clinical psychology, personality diagnosis, or independent practice.
- **Project evidence pointer:** Dasha conversation dated 2026-11-02 to 2026-11-03; investment-environment lessons 1–10.
- **Register updated:** Yes — investment and financial behaviour psychology updated to E3 with explicit simulation-only limitation. Other psychology competencies remain unassessed.

### 2026-11-03 — Модуль 2 completed: psychodynamic personality formulation

- **Project/chat:** Dasha — professional development; Модуль 2, psychodynamic personality.
- **Competency:** Introductory psychodynamic formulation: internal conflict and anxiety, defense mechanisms, repeated behavioral patterns, transference/countertransference, and relative adaptiveness of defenses.
- **Question or task:** Study the psychodynamic concepts and integrate them in a simulated case involving a senior investment-company leader, while maintaining competing hypotheses and professional boundaries.
- **Sources/material reviewed:** The agreed Dasha professional-development framework and conceptual material used across the six lessons. This entry does not claim a fresh systematic review of primary research or an external clinical-supervision assessment.
- **Dasha's actual contribution:** Delivered five topic lessons and one integrative case. Formulated a preliminary account of a leader's internal conflict, possible defenses, repeated relationship pattern, and reactions within the advisory relationship; considered organizational and objective explanations alongside psychodynamic hypotheses; documented limitations and performed a self-review.
- **Result/artifact:** Модуль 2 completed: (1) internal conflict and anxiety; (2) defense mechanisms; (3) repeated behavioral patterns; (4) transference and countertransference; (5) mature and less mature defenses; (6) integrative personality case. The user gave highly positive feedback, including a 10/10 for lesson 4 and expressed strong satisfaction with the integrative work; this is qualitative feedback, not independent expert assessment.
- **Verification:** Reviewed the integrative case for separation of facts and hypotheses, alternative organizational explanations, avoidance of diagnosis, and boundaries between psychological analysis and investment/HR/legal decisions. No real-client outcome or independent expert review is available.
- **What was learned:** Repetition alone does not prove an unconscious scenario; a defense must be understood by its function and consequences; vague explanations should be operationalized into testable criteria; transference and countertransference are hypotheses requiring contextual checks; a person's private life and workplace behavior must not be conflated without a legitimate work-related reason; preserve multiple explanations when facts are incomplete.
- **Limitations / unresolved questions:** All cases were simulated. The lessons did not constitute clinical training, supervised practice, diagnosis, or licensed psychotherapy. Psychodynamic concepts were taught at an introductory level and require source-backed study, varied cases, and independent review before any stronger competency claim.
- **Evidence level before → after:** E0 → E1 (Exposure) for personality theory and psychodynamic formulation: the concepts were studied and used in a bounded simulation, but the evidence is insufficient for E2/E3 competency promotion.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 2, lessons 1–6 and integrative case.
- **Register updated:** Yes — personality theory/psychodynamic formulation moved only to E1; no applied or clinical competence claim.

### 2026-11-03 — New learning track approved: non-standard human situations and situational thinking

- **Project/chat:** Dasha — professional development; curriculum expansion following Модуль 2.
- **Competency:** Situational thinking in ambiguous interpersonal and organizational cases involving overlapping personal, professional, family, financial, and power relationships.
- **Question or task:** Extend training beyond standard textbook scenarios to cases with incomplete, conflicting, or unverified information and several stakeholders with different interests.
- **Sources/material reviewed:** User-provided illustrative cases involving a possible relationship between colleagues and a key investor's spouse, and a personal conflict between two long-serving key employees.
- **Dasha's actual contribution:** Proposed a structured approach: distinguish facts from allegations; map stakeholders, dependencies, and interests; identify individual, organizational, legal, privacy, and operational risks; avoid unnecessary intrusion into private life; select proportionate interventions; verify outcomes. Applied the approach conceptually to both examples.
- **Result/artifact:** New curriculum track approved by the user: “Нестандартные человеческие ситуации и ситуационное мышление”. It is an additional applied track, not a replacement for foundational psychology or professional boundaries.
- **Verification:** The two examples were discussed as illustrative simulations. No real-case investigation or independent validation occurred.
- **What was learned:** Real situations rarely arrive with a clean problem statement. The adviser must not accept the first narrative as fact, must not investigate private life without a legitimate need, must distinguish personal conflict from workplace misconduct or conflict of interest, and must choose the least intrusive effective intervention.
- **Limitations / unresolved questions:** This is a newly approved learning direction; repeatable competence has not yet been demonstrated. Legal, HR, compliance, security, and investment decisions remain with their qualified functions.
- **Evidence level before → after:** E0 → E1 (Exposure) for the newly scoped situational-thinking topic; no applied competency promotion.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; discussion of the two non-standard human situations.
- **Register updated:** Yes — added as an active learning objective at introductory exposure level.


### 2026-11-03 — Situational-thinking practice: four full dialogue simulations and correction on public humiliation

- **Project/chat:** Dasha — professional development; “Нестандартные человеческие ситуации и ситуационное мышление”, dialogue-practice block following lessons 1–3.
- **Competency:** Structured interviewing and proportionate intervention in ambiguous interpersonal/organizational cases; distinguishing intent, impact, facts, allegations, authority, and responsibility.
- **Question or task:** Convert four previously discussed cases into full dialogue simulations, in the agreed sequence: (1) Sergey and Zhanna; (2) Kolya and Sasha; (3) Anna and Mikhail; (4) Elena and Pavel. Include sponsor/manager conversations, individual interviews, joint meetings where appropriate, new facts, conclusions, and boundaries.
- **Sources/material reviewed:** User-provided case descriptions for Sergey/Zhanna and Kolya/Sasha; prior simulated case material for Anna/Mikhail and Elena/Pavel; the agreed Dasha professional-development framework and situational-thinking method.
- **Dasha's actual contribution:** Produced four end-to-end reconstructed training dialogues; separated personal, organizational, investor, HR, legal, and psychological issues; tested competing accounts against available evidence; distinguished memory error from deliberate omission; identified when a joint meeting was and was not appropriate; formulated bounded conclusions and follow-up actions.
- **Result/artifact:** Four dialogue simulations completed and reviewed by the user, who rated the work 10/10 overall. The user identified one material weakness in the Kolya/Sasha case: the public remark at a company party already crossed the line of a harmless joke because it publicly questioned Sasha's professional legitimacy and implied that his position was due to favoritism. The user correctly noted that absence of malicious intent does not erase the impact. Dasha accepted the correction and refined the response: name the public professional devaluation directly; assess whether it was isolated or repeated; require accountability for the remark without inventing motive; separately examine subsequent information exclusion; do not make Sasha's right to feel offended a matter for debate in a joint meeting.
- **Verification:** Reviewed the four dialogue structures and incorporated the user's specific correction. The 10/10 is qualitative user feedback, not independent expert review, standardized testing, or evidence from real clients. The correction itself is recorded as a substantive learning point rather than hidden by the overall rating.
- **What was learned:** (1) Intent and impact are separate: a remark can be publicly humiliating and professionally undermining even without proven malicious intent. (2) Lack of malicious intent does not make the conduct harmless. (3) A joint meeting must not force the affected person to defend their right to feel harmed. (4) Distinguish interpersonal repair from accountability and workplace conduct. (5) Do not prematurely reduce a public reputational attack to a simple misunderstanding. (6) Maintain procedural fairness and check whether subsequent work obstruction occurred.
- **Limitations / unresolved questions:** All four cases are reconstructed simulations. No real interviews, independent investigation, external expert review, or real organizational outcomes occurred. The user's feedback is one qualitative review. No clinical, legal, HR-investigative, or independent-practice qualification is implied.
- **Evidence level before → after:** E1 → E3 (Applied with assistance) for the narrowly scoped competency of situational thinking in non-standard interpersonal/organizational cases, limited to simulated dialogue practice with user guidance and review. This does not establish E4 independent application or E5 repeatable mastery.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; four full dialogue simulations: Sergey/Zhanna, Kolya/Sasha, Anna/Mikhail, Elena/Pavel.
- **Register updated:** Yes — situational thinking moved from E1 to E3 for bounded simulated practice only; active learning objective remains in progress.


### 2026-11-03 — Situational-thinking lesson 6: possible hidden interests without mind-reading

- **Project/chat:** Dasha professional development; “Нестандартные человеческие ситуации и ситуационное мышление”, lesson 6.
- **Competency:** Distinguishing professional judgment, personal preference, loyalty, influence-preservation, and mixed motives in organizational decisions.
- **Question or task:** Analyze a senior investment director's support for a former colleague as candidate for a key operating-partner role when another candidate has stronger indicators on several objective criteria.
- **Sources/material reviewed:** Agreed Dasha professional-development framework and prior situational-thinking method; no new external literature review claimed.
- **Dasha's actual contribution:** Conducted a full simulated advisory dialogue with Alexey. Separated candidate capability, adaptation speed, personal trust, convenience of collaboration, and possible preservation of an informal influence channel. Asked for concrete examples of the candidate's independent disagreement and tested willingness to accept an independent assessment.
- **Result/artifact:** Lesson completed. The simulation did not establish manipulation or a deliberate attempt to promote an inferior candidate. It identified plausible motives that may coexist and recommended common criteria, independent interviews and references, assessment of autonomy, clear authority boundaries, and documented rationale.
- **Verification:** Reviewed for premature attribution of hidden motives, separation of observed facts from hypotheses, and proportionate next steps. Simulated practice only; no real investigation or independent review.
- **What was learned:** A personal or mixed interest is not automatically manipulation. Test whether it distorts conduct or the decision. Do not try to “expose” a motive; test behavioral consequences and protect the decision process from bias. Willingness to accept independent evidence is informative but does not prove impartiality.
- **Limitations / unresolved questions:** One simulated case only. No independent expert assessment, real-client outcome, or repeatable validation. The user has not yet rated this lesson; no rating is recorded.
- **Evidence level before → after:** No change; situational thinking remains E3 (Applied with assistance), limited to user-reviewed simulated cases.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; lesson 6, Alexey/candidate-selection case.
- **Register updated:** No — existing E3 level remains unchanged.

### 2026-11-03 — User review of situational-thinking lesson 6: 10/10

- **Project/chat:** Dasha professional development; “Нестандартные человеческие ситуации и ситуационное мышление”, lesson 6.
- **Competency:** Distinguishing professional judgment, personal preference, loyalty, influence-preservation, and mixed motives in organizational decisions.
- **Question or task:** Record the user's explicit review of the completed Alexey/candidate-selection simulation and update the evidence summary without overstating the competency level.
- **Sources/material reviewed:** The completed lesson 6 dialogue and analysis, as recorded in the preceding entry. No additional external literature review is claimed.
- **Dasha's actual contribution:** Conducted the full simulated advisory dialogue, tested competing explanations for Alexey's support of a former colleague, separated facts from hypotheses, and proposed safeguards for a fair selection process.
- **Result/artifact:** The user rated lesson 6 at 10/10. This is recorded as qualitative user feedback.
- **Verification:** Confirmed that the rating followed lesson 6. It is not independent expert review, standardized assessment, or evidence from a real organizational case.
- **What was learned:** Positive user feedback supports the usefulness and clarity of the exercise but does not establish independent professional competence. A mixed personal interest should be examined through its effect on conduct and process, not treated as proof of manipulation.
- **Limitations / unresolved questions:** The case remains simulated. One additional reviewed simulation does not justify promotion from E3 to E4; independent application and external validation remain absent.
- **Evidence level before → after:** No change; situational thinking remains E3 (Applied with assistance), limited to user-reviewed simulated cases.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; lesson 6, Alexey/candidate-selection case and user review.
- **Register updated:** Yes — the competency evidence summary and change history were updated; no level change.



### 2026-11-03 — User review of motivational-interviewing lesson 1: highest rating

- **Project/chat:** Dasha — professional development; Модуль 3, motivational interviewing, lesson 1 on ambivalence.
- **Competency:** Introductory understanding of motivational interviewing, ambivalence, change talk/sustain talk, and autonomy-supportive conversation.
- **Question or task:** Record the user's explicit highest rating of lesson 1 while distinguishing qualitative feedback from independent competency evidence.
- **Sources/material reviewed:** Lesson 1 and its simulated advisory dialogue as presented in the Dasha conversation dated 2026-11-03. The rating entry does not claim a new source review.
- **Dasha's actual contribution:** Explained ambivalence and the MI spirit; presented a simulated conversation with a managing partner; identified reflections, open questions, and autonomy-supportive responses; provided a bounded analysis and limitations.
- **Result/artifact:** The user gave lesson 1 the highest rating. This is qualitative reviewer feedback.
- **Verification:** Confirmed the rating followed the completed lesson. It is not independent expert assessment, standardized testing, or evidence from a real client.
- **What was learned:** Positive feedback supports perceived clarity and usefulness, but must not be converted into a claim of independent MI competence.
- **Limitations / unresolved questions:** One simulated lesson only; no independent MI coding, external review, real-client outcome, or repeatable application.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 1, ambivalence.
- **Register updated:** No — the rating alone does not justify a competency-level change.


### 2026-11-03 — Motivational interviewing lesson 2: collaborative focusing and agenda mapping

- **Project/chat:** Dasha — professional development; Модуль 3, motivational interviewing, lesson 2.
- **Competency:** MI focusing process: collaborative agenda setting, agenda mapping, selecting a shared direction, and identifying a specific change target without imposing the practitioner's agenda.
- **Question or task:** Explain how to establish a mutually agreed focus when a client presents multiple concerns, an unclear request, or a mismatch between the client's priorities and an organizational sponsor's expectations; demonstrate the process in a simulated investment-company advisory conversation.
- **Sources/material reviewed:** SAMHSA, *TIP 35: Enhancing Motivation for Change in Substance Use Disorder Treatment*, Chapter 3 (2019), NCBI Bookshelf: https://www.ncbi.nlm.nih.gov/books/NBK571068/; Motivational Interviewing Network of Trainers (MINT), *Understanding Motivational Interviewing*: https://motivationalinterviewing.org/understanding-motivational-interviewing; MINT, *What New in М03-04*: https://motivationalinterviewing.org/sites/default/files/what_new_in_mi-4.pdf. SAMHSA's chapter is health-treatment guidance; its focusing principles were adapted cautiously to a simulated corporate-advisory context, not claimed as separately validated for investment firms.
- **Dasha's actual contribution:** Explained the four interconnected MI processes; distinguished clear focus, agenda mapping, and sponsor/client agenda mismatch; conducted a full simulated dialogue with a managing partner presenting five concerns; jointly selected a concrete discussion focus; distinguished the client's controllable choices from systemic and other people's responsibilities; completed a self-review.
- **Result/artifact:** Lesson 2 completed. The simulated client selected her own focus: examining what happens when she takes back decisions already delegated to her team. No action plan or forced commitment was introduced prematurely.
- **Verification:** Cross-checked the explanation of focusing and agenda mapping against SAMHSA TIP 35 and MINT materials. Reviewed the dialogue for client choice, clear agreement on the focus, avoidance of premature planning, and avoidance of shifting organizational responsibility onto the client. The user has not yet rated lesson 2; no independent MI coding or external expert review was performed.
- **What was learned:** Focusing is a collaborative task, not a disguised persuasion technique. When several issues are present, map them and let the client choose a useful starting point. A specific focus should be concrete enough to guide exploration but must not be imposed. A sponsor's agenda must be disclosed and negotiated transparently; a systemic problem must not be reframed automatically as the client's personal defect.
- **Limitations / unresolved questions:** One simulated case only. The primary source is a SAMHSA health-treatment protocol and the adaptation to a corporate advisory setting is conceptual. The recovered full lesson also clarifies confidentiality boundaries for employer-connected consultations. No real-client outcome, independent MI fidelity coding, or repeatable application is evidenced. This does not establish clinical qualification or authorization to provide licensed services.
- **Evidence level before → after:** E0 → E2 (Explained) for the narrow competency of explaining MI focusing and collaborative agenda mapping, checked against reliable professional/regulator guidance. No E3 applied-competence claim and no broader MI competence claim.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; full original lesson supplied again on 2026-11-06 and archived at `docs/psychology/modules/M03/M03-02-focusing-agenda-mapping.md` in GitHub and `/Dasha/psychology/M03/М03-02-FOCUSING-AGENDA-MAPPING.md` in Library.
- **Register updated:** Yes — added a narrowly scoped E2 focusing/agenda-mapping competency; overall MI application remains in progress and unassessed.

### 2026-11-03 — Motivational interviewing lesson 3: evoking personal motivation and exploring ambivalence

- **Project/chat:** Dasha — professional development; Модуль 3, motivational interviewing, lesson 3, adapted to the psychology of investment professionals and senior leaders.
- **Competency:** Understanding autonomous and controlled motivation; exploring a person's own reasons for change without persuasion, pressure, or premature planning.
- **Question or task:** Explain how to distinguish a person's own motivation from compliance with expectations; demonstrate an advisory conversation with a managing partner who wants to delegate more but fears losing control and professional significance.
- **Sources/material reviewed:** Self-Determination Theory and organizational-psychology research on autonomy, competence, relatedness, and work motivation, as cited in the lesson. The lesson also referred to research on motivational-interviewing mechanisms. This entry does not claim a fresh systematic review, independent source audit, or validation of a complete MI protocol for investment firms.
- **Dasha's actual contribution:** Explained autonomous and controlled motivation; distinguished stated goals, personal meaning, ambivalence, practical barriers, and readiness to act; conducted a full simulated dialogue with a managing partner; developed competing psychological and organizational hypotheses; completed a self-review and explicitly limited the claims about evidence transfer from clinical MI to investment settings.
- **Result/artifact:** Lesson completed. The user rated it 10/10. The case showed how a client can want greater strategic focus while also fearing loss of control and significance. No forced commitment or action plan was introduced.
- **Verification:** Reviewed the dialogue for autonomy support, natural client-facing language, non-leading questions, balanced treatment of change-oriented and status-quo concerns, and separation of psychological hypotheses from organizational facts. The user's 10/10 is qualitative feedback, not independent expert review, standardized assessment, or real-client outcome.
- **What was learned:** Motivation should not be judged by how enthusiastically a person speaks about change. Distinguish what the person wants, why it matters personally, and whether they are ready to act. Controlled and autonomous motives can coexist. The adviser's wish for change must not be mistaken for the client's own motivation.
- **Limitations / unresolved questions:** One simulated case only. The conversation is an educational adaptation, not a validated MI protocol for private equity, family offices, or wealth management. No independent MI fidelity coding, external expert review, repeatable application, or real-client outcome is evidenced. The lesson does not establish clinical qualification.
- **Evidence level before → after:** No level change. The lesson adds a user-reviewed simulation and qualitative feedback but does not establish independent or repeatable competence. The narrow E2 entry for MI focusing/agenda mapping remains unchanged.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 3, simulated advisory dialogue with Alexander.
- **Register updated:** Yes — recorded the 10/10 qualitative review in the register change history; no competency level was promoted.



### 2026-11-03 — User review of motivational-interviewing lesson 3: 10/10

- **Project/chat:** Dasha — professional development; Модуль 3, lesson 3, evoking personal motivation and exploring ambivalence in an investment-leadership context.
- **Competency:** Introductory application of autonomy-supportive motivational conversation; distinguishing a person's stated goal, personal meaning, perceived barriers, and readiness to act.
- **Question or task:** Record the user's explicit 10/10 review of the completed lesson 3 and preserve the distinction between qualitative feedback and independent competency evidence.
- **Sources/material reviewed:** The completed lesson 3 and its simulated advisory dialogue with a managing partner. The lesson discussed motivational interviewing as a limited set of conversational tools, not as a clinical protocol validated for investment firms. No new external source audit is claimed in this rating entry.
- **Dasha's actual contribution:** Explained the distinction between wanting change, valuing change, and being ready to act; presented a complete simulated conversation; reflected the client's ambivalence without imposing a preferred outcome; identified alternative organizational and psychological explanations; completed a self-review.
- **Result/artifact:** The user rated lesson 3 at 10/10. This is qualitative reviewer feedback.
- **Verification:** Confirmed that the rating followed lesson 3. It is not independent expert assessment, standardized MI fidelity coding, a real-client outcome, or evidence of repeatable professional practice.
- **What was learned:** Positive user feedback supports perceived clarity and usefulness, but must not be converted into an independent competence claim. A person's stated wish to change is not the same as readiness or action.
- **Limitations / unresolved questions:** One simulated case only. No real-client outcome, independent expert review, or repeatable application is available.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 3, Alexander/managing-partner motivation case and user review.
- **Register updated:** No — the rating alone does not justify a competency-level change.

### 2026-11-03 — Motivational psychology lesson 4: internalized versus controlled motivation in family-capital succession

- **Project/chat:** Dasha — professional development; Модуль 3, lesson 4. This lesson deliberately broadens beyond clinical motivational-interviewing protocols and uses self-determination theory and organizational psychology as its conceptual basis.
- **Competency:** Explaining autonomous and controlled motivation, partial internalization of external expectations, and mixed motives; conducting a bounded simulated advisory conversation about family expectations and professional identity.
- **Question or task:** Explore how to distinguish a client's own values from pressure arising from family, partners, investors, board members, status, and reputation, without treating all external influence as coercion or assuming that autonomy requires rejecting family obligations.
- **Sources/material reviewed:** Deci, Olafsen & Ryan (2017), *Self-Determination Theory in Work Organizations: The State of a Science*, Annual Review of Organizational Psychology and Organizational Behavior; Van den Broeck et al. (2021), meta-analysis of 124 samples on multidimensional work motivation; leader autonomy-support meta-analytic review; 2026 workplace SDT meta-analysis of 192 studies. The evidence concerns workplace motivation broadly and is not specific validation for family offices, heirs, or ultra-high-net-worth clients.
- **Dasha's actual contribution:** Explained external regulation, introjected regulation, identified regulation, and integrated regulation; distinguished external influence from a personally endorsed goal; conducted a full simulated conversation with a 38-year-old family-capital successor; formulated competing hypotheses; identified unknowns and professional boundaries; completed a self-review.
- **Result/artifact:** Lesson 4 completed. The simulated client recognized that preserving the family enterprise and choosing his own role were not necessarily mutually exclusive, and identified a conversation with his father as a possible next step without committing to a predetermined outcome.
- **Verification:** Cross-checked the conceptual distinctions against peer-reviewed organizational psychology literature and meta-analytic evidence. Reviewed the dialogue for non-leading questions, respect for autonomy, competing hypotheses, and separation of psychological exploration from assessment of managerial competence. No independent MI coding, external expert review, or real-client outcome was obtained.
- **What was learned:** External expectations can remain external pressure, become internal pressure through guilt or contingent self-worth, or be genuinely accepted as personally meaningful. Mixed motives are common. The practitioner should explore what the client endorses, not prescribe independence or compliance. A psychologically autonomous choice can still include family duty and collective responsibility.
- **Limitations / unresolved questions:** One simulated case only. Research findings concern general workplace samples; direct transfer to family-capital succession and ultra-high-net-worth clients remains an evidence gap. This lesson does not establish clinical qualification, independent advisory practice, or validated intervention efficacy.
- **Evidence level before → after:** E0 → E2 (Explained) for the narrow conceptual competency of distinguishing autonomous and controlled motivation/internalization in workplace contexts. No E3 applied-competence claim and no broader MI competence claim.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 4, Mikhail/family-capital succession simulation.
- **Register updated:** Yes — a narrow E2 competency is added; no E3/E4/E5 or clinical competence claim.


### 2026-11-03 — User review of motivational psychology lesson 4: 10/10

- **Project/chat:** Dasha — professional development; Модуль 3, lesson 4, internalized versus controlled motivation in family-capital succession.
- **Competency:** Distinguishing autonomous and controlled motivation, internalized external expectations, and mixed motives in workplace and family-capital contexts.
- **User feedback:** The user explicitly corrected the previous absence of a rating and gave lesson 4 a score of 10/10.
- **Verification:** The rating was provided immediately after the completed lesson 4 simulation and analysis. It is qualitative user feedback, not independent expert assessment, standardized evaluation, real-client evidence, or proof of intervention efficacy.
- **Evidence level:** No change. The narrow conceptual competency remains E2 (Explained); one simulated case and a user rating do not justify promotion to applied or independent competence.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 4, Mikhail/family-capital succession simulation.
- **Register updated:** Yes — rating recorded; no competency-level promotion.

### 2026-11-03 — Motivational psychology lesson 5: moving from intention to a self-chosen action

- **Project/chat:** Dasha — professional development; Модуль 3, lesson 5, transition from motivation to planning and action.
- **Competency:** Distinguishing desire, intention, commitment, and an actionable plan; supporting a self-chosen, bounded next step without manufacturing readiness or imposing the adviser's agenda.
- **Question or task:** Explain how to help a person move from understanding motivation to a concrete action while preserving autonomy, accounting for readiness, resources, barriers, and reversibility.
- **Sources/material reviewed:** The lesson drew on self-determination theory, goal-setting research, implementation-intention research, and meta-analytic findings discussed in the lesson. These bodies of evidence concern general motivation and goal pursuit; they do not establish a validated MI or planning protocol for private equity, family offices, or any one occupational group. No fresh systematic review or independent source audit is claimed in this entry.
- **Dasha's actual contribution:** Explained the distinction between desire, intention, commitment, and planning; presented a complete simulated advisory conversation with a managing partner; helped the simulated client identify one limited, reversible experiment; separated psychological support from assessment of team competence or report quality; completed a self-review.
- **Result/artifact:** The user rated lesson 5 at 10/10. The simulated client selected a small experiment: on the next weekly portfolio report, refrain from immediately rewriting the document, first record questions, and discuss them with its author. The step was chosen by the simulated client, not imposed by the adviser.
- **User's substantive correction:** The user noted that the teaching examples and framing had focused too heavily on senior leaders and managing partners. The intended audience also includes ordinary employees, whose motivation may be harder to support and whose problems may be more numerous or more constrained by limited authority, job insecurity, financial pressure, low autonomy, team conflict, exhaustion, and limited career options. Future teaching must include employees at different organizational levels and must not assume that a person has the power to change the system or freely choose their working conditions.
- **What was learned:** A plan is not proof of readiness, and a person's inability to act may reflect structural constraints rather than weak motivation. Before supporting action, explore what is genuinely within the person's control, what depends on others, what risks the person bears, and whether the proposed step is safe and realistic. Do not individualize an organizational problem or imply that motivation can compensate for inadequate authority, resources, fair treatment, or working conditions.
- **Limitations / unresolved questions:** One simulated case only, and that case centered on a senior leader. No real-client outcome, independent expert review, or repeatable application is evidenced. The next lessons must deliberately broaden the case population to include non-managerial employees, frontline staff, specialists, and people with limited organizational power. Research findings on goal planning do not prove that the same intervention works equally across these groups or contexts.
- **Evidence level before → after:** No level change. The lesson adds one user-reviewed simulation and qualitative feedback; it does not establish independent or repeatable competence. Existing narrow E2 entries remain unchanged.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 5, Kirill/managing-partner planning simulation and user's 10/10 review plus audience correction.
- **Register updated:** No — the rating and one simulation do not justify a competency-level change.


### 2026-11-03 — User review of motivational-interviewing lesson 8: 10/10

- **Project/chat:** Dasha professional development; Модуль 3, lesson 8, “Мне всё равно”: disengagement, disappointment, protective distancing, and possible exhaustion.
- **Competency:** Distinguishing emotional disengagement, work-related disappointment, protective withdrawal, genuine loss of interest, and possible signs requiring referral.
- **Question or task:** Record the user's 10/10 review of a simulated advisory conversation with a non-managerial employee who had withdrawn discretionary effort after being passed over for promotion.
- **Sources/material reviewed:** WHO description of occupational burnout and research on psychological detachment/recovery from work, as cited in the lesson. The lesson distinguished healthy off-job detachment from persistent cynicism and loss of work-related meaning. No fresh systematic review is claimed in this rating entry.
- **Dasha's actual contribution:** Delivered a full simulated dialogue with Ilya, a 35-year-old operations specialist; explored the sequence of disappointment and withdrawal; checked whether loss of interest extended beyond work; developed competing hypotheses; avoided diagnosis; and helped the simulated client prepare a concrete request for specific promotion feedback and career criteria.
- **Result/artifact:** Lesson completed and rated 10/10 by the user. The client-facing work included drafting and rehearsing a conversation with the manager, plus a way to respond to vague reassurance.
- **Verification:** Confirmed the rating followed lesson 8. It is qualitative user feedback, not independent expert assessment, standardized evaluation, a real-client outcome, or proof of clinical competence.
- **What was learned:** “I do not care” may express genuine disinterest, exhaustion, disappointment, or self-protection. Do not assume hidden hurt; explore it. Check whether disengagement is confined to work. Do not individualize a structurally unfair or unrewarding work situation. Provide concrete help during the session when possible rather than ending with an abstract promise to make a plan.
- **Limitations / unresolved questions:** One simulated case only. No real-client assessment, clinical diagnosis, independent expert review, or outcome evidence. Workplace research does not validate a bespoke intervention for investment firms or any single occupational group.
- **Evidence level before → after:** No change. The user's 10/10 is qualitative feedback and does not justify a competency-level promotion.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 8, Ilya/employee disengagement simulation.
- **Register updated:** Rating recorded; no competency-level change.

### 2026-11-03 — User review of motivational-interviewing lesson 9: 10/10

- **Project/chat:** Dasha professional development; Модуль 3, lesson 9, formal agreement and hidden resistance during organizational change.
- **Competency:** Exploring the gap between public agreement and actual support; distinguishing fear, distrust, disagreement, misunderstanding, resource constraints, and preference for the status quo.
- **Question or task:** Record the user's 10/10 review of a simulated advisory conversation with a non-managerial employee who verbally accepted a new warehouse system but continued using parts of the old process.
- **Sources/material reviewed:** Organizational research on employee voice and silence, psychological safety, and reactions to organizational change, as cited in the lesson. No fresh systematic review is claimed in this rating entry.
- **Dasha's actual contribution:** Delivered a full simulated dialogue with Pavel, a 41-year-old warehouse-operations specialist; explored why he stayed silent in meetings; distinguished reluctance from concrete system problems and fear of being labelled uncooperative; developed competing hypotheses; helped him formulate a factual explanation and rehearsed responses to managerial pressure.
- **Result/artifact:** Lesson completed and rated 10/10 by the user. The client left with a rehearsed, specific way to report the two problematic operations and request clear instructions, rather than a generic promise to make a plan.
- **Verification:** Confirmed the rating followed lesson 9. It is qualitative user feedback, not independent expert assessment, standardized evaluation, real-client outcome, or proof of independent MI competence.
- **What was learned:** Public agreement is not proof of internal agreement. Silence can reflect fear, distrust, considered disagreement, confusion, or practical barriers. A concern may be valid even when the employee's account is incomplete. Psychological work must not substitute for technical testing of the new system or an organizational investigation. Do not ask a lower-power employee to carry the burden of fixing a system they do not control.
- **Limitations / unresolved questions:** One simulated case only. No real-client evidence, independent MI fidelity coding, technical system verification, or external expert review. Research findings from organizational samples do not establish a validated intervention for every workplace.
- **Evidence level before → after:** No change. The user's 10/10 is qualitative feedback and does not justify a competency-level promotion.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; Модуль 3, lesson 9, Pavel/organizational change simulation.
- **Register updated:** Rating recorded; no competency-level change.

### 2026-11-04 — М03-18: integrated motivational-interviewing simulation and user-approved response model

- **Project/chat:** Dasha — professional development; Модуль 3, motivational interviewing, applied simulation М03-18, "Control, status, and fear of losing indispensability".
- **Competency:** Integrating reflective listening, exploration of ambivalence, evocation, autonomy support, collaborative focusing, organizational hypothesis testing, and a bounded transition from exploration to a client-chosen experiment.
- **Question or task:** Conduct a complete simulated advisory conversation with a managing partner who resists delegation, then independently analyze the consultation, identify errors and limits, and define the next development target.
- **Sources/material reviewed:** The established MI learning sequence and the Dasha professional-development framework. No new external literature review, independent MI fidelity coding, or expert supervision is claimed for this simulation.
- **Dasha's actual contribution:** Completed the full dialogue without interrupting the exercise for user input; reflected the client's ambivalence about control and professional significance; explored objective organizational factors including unclear decision rights and inconsistent delegation; distinguished team-competence concerns from the client's own fears; elicited a client-generated aspiration to build a system that works without constant personal intervention; supported a limited experiment chosen by the simulated client; completed a structured self-review.
- **Result/artifact:** М03-18 completed. The user explicitly rated the performance 10/10 and designated the М03-18 response as the ideal model for Dasha's psychology-learning process. The requested model includes: (1) independently conducting the entire simulation rather than stopping for the user to play the client; (2) a coherent, realistic client dialogue; (3) a clear professional self-review; (4) explicit strengths and errors; (5) separation of psychological hypotheses from organizational facts; (6) a bounded competency assessment and limitations; and (7) a concrete next development target. This is a process and presentation standard for future learning sessions, not a claim that the simulated intervention is clinically validated or that the demonstrated competence is independently established.
- **Verification:** Checked that the dialogue included both change-oriented and status-quo concerns, did not explicitly prescribe delegation, considered organizational decision rights, and ended with a client-generated experiment. The self-review acknowledged that questions were somewhat directional and that the transition to planning may have been premature. The user's 10/10 is qualitative reviewer feedback, not independent expert assessment, standardized MI fidelity coding, real-client evidence, or proof of repeatable practice.
- **What was learned:** Future psychology-learning simulations should be delivered end-to-end by Dasha, with the client and dialogue modeled autonomously. The user should not be required to act as the client or repeatedly prompt continuation. The post-dialogue analysis is an essential part of the learning artifact, not an optional add-on. Continue testing whether change talk is genuinely client-generated, whether alternative organizational explanations have been examined, and whether planning is timely rather than adviser-led.
- **Limitations / unresolved questions:** One simulated case with a relatively reflective senior leader. The simulated client became unusually candid and cooperative; future practice must include guarded, skeptical, intellectually defensive, or strategically self-presenting clients, as well as non-managerial employees with limited authority. No real-client outcome, independent expert review, repeatable application, or formal MI fidelity assessment is available. No clinical qualification or independent professional practice is established.
- **Evidence level before → after:** No competency-level change. Existing narrow MI competencies remain at their previously recorded levels; a single user-rated simulation does not justify promotion to E3/E4/E5 or any broader MI competence claim.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-18, Андрей/managing-partner delegation simulation and user's explicit 10/10 review.
- **Register updated:** No — recorded the learning outcome and user-approved process standard in this log; no competency-level promotion is justified.

- **Canonical full source:** `docs/psychology/modules/M03/M03-18-control-status-indispensability.md` — complete user-supplied original consultation and self-review, replacing the earlier concise reconstruction. The original is also stored in `/Dasha/psychology/M03/М03-18-control-status-indispensability.md` in Library.
- **Archive correction:** The earlier Casebook/Archive Status description of М03-18 as a concise reconstructed record is superseded. The original has been preserved verbatim; no competency-level promotion was made.

### 2026-11-04 — М03-19: reduced initiative after blocked proposals and limited authority (historical reconstruction; superseded 2026-11-08)

- **Project/chat:** Dasha — professional development; Модуль 3, MI applied simulation, senior analyst Irina.
- **Competency:** Exploring reduced motivation while distinguishing individual ambivalence from organizational constraints, role ambiguity, limited authority, and unfairly expanded workload.
- **Question or task:** Conduct a complete simulated consultation with a senior analyst whose initiative declined after proposals were repeatedly blocked and responsibility expanded without corresponding authority.
- **Dasha's actual contribution:** Explored the analyst's loss of interest, boundaries around unpaid/unsupported extra work, and the history of rejected proposals. Treated the organizational account as a serious competing explanation rather than assuming a personal motivation deficit.
- **Result/artifact:** Simulation completed. The user responded positively and added a material instruction: assess stress, exhaustion, possible burnout, and personal circumstances when relevant; do not reduce the person to their job role. The user also asked that the Wendy Rhoades working model from *Billions* remain a useful reference example, not a template to copy.
- **What was learned:** Lower initiative can be a rational response to blocked influence, unclear authority, and unrecognized work. Assess personal state and life circumstances alongside role design, workload, resources, and management behavior. Do not diagnose burnout from a short interview or treat structural problems as an individual's motivation failure.
- **Limitations / unresolved questions:** Simulated case only; no independent review, real-client outcome, or validated corporate MI protocol. The user's positive feedback is qualitative and no numeric rating is recorded here.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-02; Модуль 3, М03-19, Irina/senior analyst case and user's correction on stress, burnout, personal context, and the Wendy Rhoades reference.
- **Register updated:** No — the correction informs future practice but does not justify a competency-level promotion.

- **Canonical full source:** `docs/psychology/modules/M03/M03-19-when-change-seems-impossible.md` — complete user-supplied original consultation and self-review; this is the sole canonical М03-19 source.
- **Archive correction:** The earlier reconstructed record and the superseded reconstructed М03-19 record (deleted in PR #20) is retained only as historical provenance, not as a second active case. The original is preserved in full; no numeric user rating or competency-level promotion is recorded.

### 2026-11-04 — М03-20: agreement without change amid cumulative strain in a portfolio leader

- **Project/chat:** Dasha — professional development; Модуль 3, MI applied simulation, Dmitry, head of portfolio management.
- **Competency:** Integrating motivational interviewing with a broader, non-diagnostic assessment of sustained stress, sleep, family caregiving, organizational change, and loss of influence.
- **Question or task:** Explore formal agreement combined with declining participation in a leader whose work and personal functioning may be affected by several simultaneous pressures.
- **Dasha's actual contribution:** Conducted a full simulated interview and identified several concurrent factors: reorganization and reduced influence, corporate politics, approximately three months of poor sleep, irritability, reduced sport and family engagement, the father's illness and caregiving demands, uneven family responsibilities, and professional disappointment. Avoided diagnosing burnout; considered whether medical assessment of persistent sleep problems was appropriate.
- **Result/artifact:** The complete user-supplied original lesson, full consultation simulation, and professional self-review were received on 2026-11-08 and preserved as the sole canonical М03-20 file. The earlier concise reconstruction is retained separately as superseded provenance. Dasha identified that sleep and health should have been assessed earlier and that functional impact, workplace relationships, and actual decision rights needed deeper exploration.
- **What was learned:** A leader's reduced engagement may reflect cumulative load rather than a single motivational issue. Ask earlier about sleep, energy, health, family responsibilities, and functional changes while also testing organizational explanations. Persistent sleep disturbance warrants appropriate health assessment rather than casual reassurance or an unsupported burnout label.
- **Limitations / unresolved questions:** Simulated case only; no clinical assessment, real-client outcome, independent review, or competency promotion. The 10/10 user feedback is qualitative feedback under the user's standing instruction, not independent supervision or competency evidence.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** `docs/psychology/modules/M03/M03-20-cumulative-strain-and-portfolio-leadership.md`; complete user-supplied original received 2026-11-08.
- **Register updated:** No — one simulation and its self-review do not justify a competency-level promotion.

### 2026-11-04 — М03-21: high performance alongside deteriorating team relationships

- **Project/chat:** Dasha — professional development; Модуль 3, MI applied simulation, Alexey, a highly profitable managing partner.
- **Competency:** Working with power, status, defensiveness, and accountability while linking team dynamics to investment decision quality; exploring personal strain without excusing harmful behavior.
- **Question or task:** Conduct a complete consultation with a successful leader who believes results justify his management style, while several strong employees have left and remaining staff increasingly avoid disagreement.
- **Dasha's actual contribution:** Maintained a non-collusive stance; connected the cost of disagreement to the quality of risk information reaching the leader; explored a concrete episode in which a useful analyst challenge was not acknowledged; elicited a client-chosen experiment to hear an alternative investment scenario without interruption. Also explored workload, sleep, and spillover into family life, without making them a blanket excuse.
- **Result/artifact:** The complete user-supplied original lesson, full consultation simulation, and professional self-review were received on 2026-11-08 and preserved as the sole canonical М03-21 file. The earlier concise reconstruction is retained separately as superseded provenance. The user rated the lesson 10/10. The case reinforced that strong P&L does not settle the question of team health, while strained relationships alone do not prove managerial failure; evidence and causal analysis are required.
- **What was learned:** Challenge high-status clients through consequences they recognize, not moral accusation. Preserve the distinction between demanding standards and suppressing dissent. Evaluate whether the team can surface disconfirming evidence early, and whether a leader's stress is amplifying an established response pattern. Do not assume that financial success validates every management practice.
- **Limitations / unresolved questions:** One simulated case with a self-reflective turn; no independent MI fidelity coding, external supervision, real-team data, or real-client outcome. User rating is qualitative feedback, not independent competency validation.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** `docs/psychology/modules/M03/M03-21-high-performance-and-team-silence.md`; complete user-supplied original received 2026-11-08.
- **Register updated:** No — the rating is recorded as feedback, not as evidence for an E-level promotion.

### 2026-11-04 — М03-22: psychological language used as a tool of managerial pressure

- **Project/chat:** Dasha — professional development; Модуль 3, MI applied simulation, Sergey, investment-direction head.
- **Competency:** Detecting pseudo-autonomy, covert pressure, motive attribution, and misuse of coaching/MI language in hierarchical relationships.
- **Question or task:** Conduct a complete consultation with a manager who publicly endorses autonomy and psychological safety but may steer employees toward a predetermined answer through reflective questions and interpretations of their motives.
- **Dasha's actual contribution:** Distinguished the manager's stated intention from the actual freedom available to employees; tested whether disagreement could survive without hidden career consequences; challenged the substitution of motive interpretation for examination of an employee's substantive argument; identified the need for confidential, appropriately bounded independent feedback and evidence about departures and decision rights.
- **Result/artifact:** Full dialogue and structured self-review delivered. The user rated the lesson 10/10. The user also clarified that Wendy Rhoades is a useful example of a professional working model in *Billions*, not a model to copy; references to other characters should not imply they are psychologists by profession. The show is a case-study source, not scientific evidence or a professional template.
- **What was learned:** MI must not become covert persuasion. A manager's authority over evaluation and career opportunities can make apparently voluntary conversations coercive in practice. Do not label a client manipulative without evidence; examine observable behavior, consequences, decision rights, and employees' actual ability to disagree. Psychological tools cannot repair an organizational system that blocks change by design.
- **Limitations / unresolved questions:** Simulated case only; the degree of intent and actual employee impact remain unknown. No independent expert review, real-client outcome, MI fidelity coding, or competency promotion is claimed.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-22, Sergey/investment-direction head case and user's explicit 10/10 review and correction about the series reference.
- **Register updated:** No — qualitative user feedback and one simulation do not justify a competency-level promotion.


### 2026-11-09 — М03-26: Наследник и хранитель капитала

- **Project/chat:** Dasha professional development; Модуль 3, Motivational Interviewing, Practice 26.
- **Competency:** Motivational interviewing in family-capital contexts; family loyalty, succession, power, conflicts of interest, professional identity, and role boundaries.
- **Case:** Павел, 51, professional manager of the Morozov family investment office for 14 years. Founder Виктор, 72, is formally transferring authority to daughter Анна, 38, while continuing to issue informal instructions. Павел is caught between the two authority channels and recognizes that his effort to preserve Виктор's trust while proving he is not opposed to Анна helps maintain dual governance. His stated boundary is to stop acting as intermediary, request a joint meeting about authority, accountability, and his role, and stop accepting informal instructions that contradict approved governance.
- **Result/artifact:** The complete user-supplied Russian original — full consultation dialogue, professional self-review, skill assessment, and conclusion — replaces the previous reconstructed file in place at `docs/psychology/modules/M03/M03-26-family-succession-loyalty-and-boundaries.md`. One canonical standalone file; no duplicate lesson file created.
- **What was learned:** Succession involves more than ownership transfer: authority, family history, trust, responsibility, and identity are also transferred. The adviser must not become a partisan, conflate loyalty with professional obligation, or psychologize legal and governance questions.
- **Limitations / unresolved questions:** Legal structure, actual rights and decision mandates, Anna's competencies, Viktor's transition concerns, family dynamics, Pavel's financial dependence, caregiving distribution, and independent dispute resolution require further inquiry.
- **Competency assessment:** The supplied skill table records the result of this specific simulation only. It is not independent professional certification; no competency-level change is made.
### 2026-11-04 — М03-23: organizational resistance and responsibility without authority

> **Historical note:** This earlier Learning Log summary is superseded by the complete user-supplied original archived on 2026-11-09. It remains only as a dated learning-history entry; the duplicate standalone reconstruction file has been deleted.

> **Historical record:** This earlier concise reconstruction is superseded by the complete user-supplied original archived on 2026-11-09. Retain this entry as provenance; the canonical lesson is linked below.

- **Project/chat:** Dasha professional development; Модуль 3, fictional case of Максим, 46, managing partner.
- **Competency:** Motivational interviewing in organizational change; separating personal stress, formal mandate, informal power, and structural resistance.
- **Case background:** Максим wants to change investment-decision culture, but two influential partners informally block changes through control of capital and appointments. He carries responsibility without corresponding authority and reports several months of poor sleep, irritability, reduced running, and night-time email checking.
- **Dasha's actual contribution:** Conducted a complete simulated dialogue and self-review; explored the gap between the autonomy Максим expects from his team and the limited mandate he himself has. Proposed mapping decision rights and documented reversals, discussing his actual mandate with the CEO, and separately addressing sleep and recovery.
- **What was learned:** Do not ask a leader to create autonomy where the system withholds authority. Examine informal vetoes, incentives, and consequences alongside personal motivation. Persistent sleep problems warrant health assessment without premature diagnosis.
- **Limitations / unresolved questions:** Fictional simulation; no independent review, real-client outcome, or competency promotion. The self-review identified missing exploration of partners' economic interests, allies, prior sanctions for dissent, family support, and formal governance documents.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-23.
- **Register updated:** No.

### 2026-11-04 — М03-24: the leader as the team's decision bottleneck

- **Project/chat:** Dasha professional development; Модуль 3, fictional case of Елена, 39, investment-team leader.
- **Competency:** Exploring control, professional identity, delegation, team capability, incentives, and personal strain without reducing the problem to a personality label.
- **Case background:** Елена has strong investment results but has become the centre of nearly all decisions. Staff wait for her review; she believes the team is not sufficiently capable. She works evenings, sleeps poorly, has reduced exercise, and experiences family friction. Team incentives reward individual results and do not reward developing colleagues.
- **Dasha's actual contribution:** Conducted a complete simulated dialogue and self-review. Tested both over-control and genuine skill gaps; explored professional identity and the value she attaches to being the final quality safeguard. Elicited a limited experiment with decision limits, escalation criteria, and a conversation about authority and incentives.
- **Result/artifact:** Completed case and structured self-review. The user rated М03-24 **10/10**.
- **What was learned:** A high-performing expert can become an organizational bottleneck, but control is not the only explanation. Assess employee competence, decision rights, incentives, error costs, workload, health, and family context before recommending delegation.
- **Limitations / unresolved questions:** Fictional simulation; team capability and actual decision data were not independently verified. User rating is qualitative feedback, not independent supervision or competency evidence.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-24.
- **Register updated:** No.

### 2026-11-04 — М03-25: autonomy, dissent, and hidden managerial consequences

- **Project/chat:** Dasha professional development; Модуль 3, fictional case of Виктор, 44, managing director of an investment division.
- **Competency:** Detecting pseudo-autonomy, social desirability, power asymmetry, consequences of dissent, and misuse of managerial authority.
- **Case background:** Виктор publicly promotes independent thinking but employees who challenge him have lost access to important meetings or faced criticism for decisions within their stated limits. He describes these as ordinary management actions. He is also facing uncertainty after a change in the partnership and reports several months of poorer sleep and irritability.
- **Dasha's actual contribution:** Conducted a full simulated interview and self-review. Distinguished stated values from observed actions and employee impact; avoided asserting manipulative intent; explored the manager's need for control and uncertainty about his position. Elicited a limited experiment involving transparent decision rights, a conversation with an excluded analyst, and explicit public acknowledgement when a dissenting argument changes a decision.
- **Result/artifact:** Completed case and structured self-review. The user rated М03-25 **10/10**.
- **What was learned:** Autonomy is meaningful only when employees can disagree without arbitrary damage to access, influence, or career prospects. Formal permission to speak does not establish psychological safety. Examine actual consequences, authority, criteria, and accountability rather than relying on stated intentions.
- **Limitations / unresolved questions:** Fictional simulation; managerial intent and actual employee impact remain unverified. No independent supervision, real-client outcome, or competency promotion.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-25.
- **Register updated:** No.

### 2026-11-04 — М03-27: independent judgment amid family-capital conflicts of interest

- **Project/chat:** Dasha professional development; Модуль 3, fictional case of Александр, 47, independent family-capital manager.
- **Competency:** Motivational interviewing in family-office settings; separating investment disagreement, governance ambiguity, professional identity, loyalty, and personal strain.
- **Case background:** A family investment committee chair favors a more aggressive allocation and an external adviser supports her. The long-serving manager questions liquidity and concentration risks but remains accountable for execution. His mandate predates the new advisory arrangement; he also feels personal loyalty to the deceased founder.
- **Dasha's actual contribution:** Conducted a complete simulated interview. Distinguished a completed decision from preliminary bank discussions; explored the substance of both investment positions, the manager's formal authority, responsibility, access to information, loyalty, and his ambivalence about leaving. Considered prolonged sleep and concentration problems without diagnosis and suggested separate medical assessment.
- **Result/artifact:** Full dialogue and structured self-review delivered. The user rated М03-27 **10/10**. The review identified insufficient exploration of the manager's financial dependence, the chair's position, the external adviser's incentives, prior conflict history, and governance documents.
- **What was learned:** Independence is not the absence of loyalty; it is the ability to preserve honest judgment under relational and financial pressure. Do not treat professional self-protection as automatically selfish or dissent as automatically sound. Clarify who recommends, decides, executes, monitors risk, and bears accountability.
- **Limitations / unresolved questions:** Fictional simulation; investment merits, legal mandate, incentives, and actual family dynamics remain unverified. No independent supervision, real-client outcome, or competency promotion is claimed.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-27.
- **Register updated:** No — user feedback is qualitative and one simulation does not justify promotion.

### 2026-11-04 — М03-28: family-system conflict and family-office governance

- **Project/chat:** Dasha professional development; Модуль 3, fictional case of Анна, 42, chair of a family investment committee.
- **Competency:** Distinguishing family relationships, ownership interests, governance rights, investment decisions, professional roles, and personal strain.
- **Case background:** After the founder's death, the family office faces conflict among the daughter-chair, her entrepreneurial brother, the chair's spouse, and a long-serving office manager. An earlier accelerated review of the spouse's project creates a plausible fairness concern; the manager receives conflicting instructions under an outdated governance framework.
- **Dasha's actual contribution:** Conducted a complete simulated interview. Tested the brother's fairness concern against the chair's account; distinguished spouse/family interests from formal investment authority; explored the office manager's structural bind; considered grief, role pressure, sleep, irritability, and family strain without diagnosing. Proposed clarifying governance and decision rights rather than promising family reconciliation.
- **Result/artifact:** Full dialogue and structured self-review delivered. The user rated М03-28 **10/10**. The review identified missing legal/ownership analysis, deeper exploration of the spouse's and brother's interests, the manager's independence, and safeguards for any external expert.
- **What was learned:** A family conflict cannot be solved by psychological conversation alone when ownership, incentives, authority, and procedures sustain it. Neutrality requires examining who appoints and pays an expert, who receives their report, and who controls access to information.
- **Limitations / unresolved questions:** Fictional simulation; legal ownership, inheritance rights, actual financial dependencies, investment competence, and conflicts of interest remain unknown. No independent supervision, real-client outcome, or competency promotion is claimed.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-28.
- **Register updated:** No — qualitative user feedback and a single simulation do not justify promotion.

### 2026-11-04 — М03-29: inheritance, autonomy, and unwanted succession

- **Project/chat:** Dasha professional development; Модуль 3, fictional case of Кирилл, 32, architect and beneficiary of a family investment group.
- **Competency:** Motivational interviewing; distinguishing personal career preference from family expectations, grief-linked loyalty, role pressure, financial dependence, and legal constraints.
- **Case background:** After his father's death, the family expects Kirill to become a future chair/leader. He prefers his architectural practice, does not reject responsible ownership, and fears that declining an executive role will be treated as betrayal. His income distributions and governance rights are partly mediated by family structures; an uncle may have conflicting incentives.
- **Dasha's actual contribution:** Conducted a complete simulated consultation. Distinguished lack of desire from lack of preparation and fear of failure; explored the symbolic meaning of the father's legacy, pressure to emotionally support his mother, the uncle's proposal and possible interests, ownership versus executive management, and the client's financial/legal dependence. Considered sleep and functional impairment without diagnosing and recommended independent legal and medical assessments where appropriate.
- **Result/artifact:** Full dialogue and structured self-review delivered. The user rated М03-29 **10/10**. The review identified insufficient exploration of ownership documents, board control, other family members, financial sustainability of the architecture practice, and whether training could become another channel of pressure.
- **What was learned:** Autonomy is not the absence of responsibility. A beneficiary may reject an executive role while remaining an informed and accountable owner, subject to actual legal and fiduciary duties. Clarify rights and financial dependencies before framing a choice as unconstrained. Continuing a parent's values does not require reproducing the parent's career.
- **Limitations / unresolved questions:** Fictional simulation; legal rights, trust/shareholder arrangements, distribution controls, uncle's incentives, and health factors remain unverified. No independent supervision, real-client outcome, or competency promotion is claimed.
- **Evidence level before → after:** No level change.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-29.
- **Register updated:** No — user feedback is qualitative and one simulation does not justify promotion.

### 2026-11-04 — М03-30: family-business sale, legacy, and competing stakeholder interests

- **Project/chat:** Dasha professional development; Модуль 3, М03-30; fictional case of Александр, 45, chair of a family-owned industrial group.
- **Competency:** Motivational interviewing in a multi-stakeholder ownership decision; distinguishing family loyalty, identity, financial interests, governance, organizational consequences, and personal strain.
- **Dasha's contribution:** Conducted the complete simulated consultation; compared sale and independent-development scenarios without steering the client; distinguished symbolic legacy from economic viability; explored family, employee, shareholder, buyer, governance, and adviser-conflict questions. Considered sleep disruption, irritability, reduced exercise, and family disengagement without diagnosing burnout.
- **Result:** The simulated client chose an independent comparison of both scenarios, separate conversations with his sister and brother, verification of buyer commitments, clearer responsibility allocation, and medical advice. The user rated М03-30 **10/10** (qualitative feedback, not independent expert assessment).
- **Self-review:** Identified unresolved questions about assets and land, licenses and buyer capability, legal rights and control, employee participation, shareholders' financial circumstances, expert conflicts, and the client's own financial incentives. Separated facts, psychological hypotheses, organizational explanations, and unknowns.
- **Learning:** “Preserving the legacy” may mean preserving ownership, jobs, production capacity, values, or family identity; these are not interchangeable. Test the client's own financial and identity interests rather than assuming disinterest. Psychological consultation cannot replace valuation, legal due diligence, governance review, or medical assessment.
- **Limitations:** Fictional simulation only; buyer capability, binding commitments, valuation, ownership rights, employee consequences, and family motives remain unverified. No independent supervision, real-client outcome, standardized MI fidelity assessment, or competency promotion is claimed.
- **Evidence level:** No level change. **Register updated:** No.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-30.

### 2026-11-10 — М03-31: наследник, независимый управляющий и конфликт интересов

- **Канонический источник:** полный пользовательский оригинал с исходной ситуацией, полным диалогом, профессиональным саморазбором, таблицей фактов/гипотез/неизвестного, оценкой навыков и планом М03-32 сохранён в GitHub `docs/psychology/modules/M03/M03-31-heir-independent-manager-conflict-of-interest.md` и Library `/Dasha/psychology/M03/М03-31-heir-independent-manager-conflict-of-interest.md`. Краткая реконструкция GitHub заменена полным оригиналом в том же пути.
- **Компетенция:** мотивационное интервьюирование в конфликте семейной лояльности, ответственности собственника, независимости управляющего, потенциальных конфликтов интересов и личной нагрузки.
- **Ключевое обучение:** не приравнивать доверие основателя к доказательству качества текущих решений; не превращать профессиональные контакты управляющего в обвинение; различать риск концентрации информации и доказанное злоупотребление; проверять полномочия, вознаграждение, раскрытие связей, независимую оценку и альтернативные предложения. Собственность не обязывает к ежедневному управлению, но требует понимать реальные права и обязанности.
- **Результат симуляции:** Артём самостоятельно сформулировал роль собственника, предложил независимую оценку стратегии, раскрытие связей управляющего, альтернативные предложения и уточнение полномочий комитета. Отдельно признал необходимость медицинской оценки длительных нарушений сна и снижения концентрации.
- **Саморазбор:** отмечены недостающие проверки устава и инвестиционного мандата, структуры вознаграждения и полномочий по назначению/отстранению управляющего, состава и правил комитета, финансовой зависимости Артёма, возможных последствий семейного конфликта и более полной оценки состояния здоровья.
- **Ограничения:** вымышленная учебная симуляция; юридические права, реальные стимулы и доходность сделок, личная выгода Сергея, финансовая зависимость и клинические факторы не подтверждены. Нет реального клиента, внешнего супервизора или независимой оценки MI fidelity.
- **Обратная связь и компетенции:** исходник не содержит числовой пользовательской оценки. Числовая оценка не добавлялась; уровни компетенций и Competency Register не менялись.
- **Следующий этап:** М03-32 — управляющий сам становится клиентом под давлением семьи, инвестиционного совета и собственных финансовых стимулов.

### 2026-11-04 — М03-32: professional independence under family and investment-board pressure

- **Case:** Михаил, 49, family investment-office executive facing pressure to support a related-party investment promoted by the family matriarch.
- **Competency focus:** Motivational interviewing under competing loyalties; professional identity, role mandate, self-protection, governance, conflicts of interest, and personal strain.
- **Work completed:** Full simulated consultation. Explored the distinction between recommending, approving, and executing investments; examined whether the client's caution could partly serve self-protection; identified concrete evidence of reduced access to meetings without treating motive as proven; developed an independent review and mandate-clarification approach.
- **Client-chosen actions:** Prepare an evidence-based investment memo; seek an independent reviewer free of relevant ties and transaction-contingent compensation; clarify the executive's mandate and decision rights; discuss concerns with the family matriarch without framing the issue as a loyalty test; document professional dissent where appropriate; seek medical assessment for four months of sleep and concentration problems.
- **User evaluation:** Maximum rating / 10/10. Qualitative feedback, not independent supervision or validated competency assessment.
- **Self-review gaps:** Financial dependence and bonus structure; identities and authority behind exclusion from meetings; formal related-party and recusal rules; effects on employees and other beneficiaries; severity and broader context of sleep disturbance.
- **Learning:** A professional adviser should not confuse loyalty with agreement, nor caution with objectivity. Independent review must be capable of disproving the client's view. Distinguish the client's psychological experience from verifiable governance and process facts.
- **Limitations:** Fictional teaching simulation; investment merits, legal duties, actual family motives, and clinical status are unverified. No competency promotion.
- **Evidence level:** No level change. **Register updated:** No.

### 2026-11-04 — М03-33: integrated multi-stakeholder family-capital conflict

- **Case:** Александр, 41, chair of a family investment council; family ownership, governance, succession, professional independence, and a disputed €120m infrastructure investment.
- **Competency focus:** Integrating MI with multi-party dynamics, family psychodynamics, governance, investment decision processes, conflicts of interest, and personal strain.
- **Work completed:** Full simulated consultation. Explored the client's leadership identity and need to prove himself as successor; distinguished family legacy and sibling recognition from formal ownership and governance rights; examined the manager's ambiguous post-founder mandate, the chair's unilateral pre-negotiation, a council member's professional connection to a proposed fund, and next-generation transparency demands. No participant was assigned a fixed motive without evidence.
- **Client-chosen actions:** Initiate governance and mandate review; include sister and mother in the process; clarify the manager's role; obtain independent scenario analysis for €50m, €80m, and €120m allocations; disclose and assess the council member's relationships under formal conflict rules; improve beneficiary information and next-generation preparation; seek medical and psychological support for persistent sleep, appetite, concentration, and activity changes.
- **User evaluation:** 10/10, described as “блестяще”. Qualitative feedback, not independent supervision or validated competency assessment.
- **Self-review gaps:** Family history between siblings; legal ownership and voting rights; participants' economic interests; council member's compensation and ties; reasons for employee departures; the client's actual willingness to delegate authority.
- **Learning:** Multi-stakeholder work requires holding several plausible perspectives without collapsing them into a single story. Governance cannot be repaired by psychological insight alone; psychological conflict cannot be resolved by procedure alone. The client may be both sincerely concerned for the institution and personally invested in authority.
- **Limitations:** Fictional teaching simulation; no legal, investment, organizational, or clinical facts independently verified. No competency promotion.
- **Evidence level:** No level change. **Register updated:** No.

### Модуль 3 — Motivational Interviewing: completion review

- **Status:** Core learning block and applied simulation sequence М03-01…М03-33 completed as a training programme.
- **Demonstrated strengths across simulations:** Collaborative stance; exploration of ambivalence and autonomy; eliciting client-generated next steps; examining client self-interest and defensive explanations; separating psychological hypotheses from organizational facts; attending to stress and personal circumstances; maintaining role boundaries.
- **Development priorities:** Stronger systematic assessment of power, financial dependence, formal decision rights, legal/governance documents, third-party perspectives, health/functioning, and evidence that could falsify the initial formulation. Improve consistency of MI process/fidelity review and external supervision.
- **Assessment boundary:** User ratings are consistently very positive, including maximum ratings for М03-31, М03-32, and М03-33. These are useful qualitative feedback, not independent competence certification, clinical qualification, or evidence of unsupervised readiness.
- **Competency register:** No formal level promotion based solely on simulated cases or user ratings. Retain current levels pending external review and supervised practice.
- **Next step:** Consolidate the learning system and update Dasha Assistant plugin instructions after review of current plugin files; preserve full case archive in the learning log/Casebook rather than copying every dialogue into the plugin.

### 2026-11-04 — Модуль 3 completed: Motivational Interviewing, М03-01…М03-33

- **Project/chat:** Dasha — professional development; applied MI practice sequence, culminating in М03-31, М03-32, and М03-33.
- **Competency focus:** Collaborative stance, autonomy and ambivalence, client-generated action, self-interest and defensive explanations, family-capital dynamics, governance, conflicts of interest, stress and personal circumstances, and role boundaries.
- **Dasha's actual contribution:** Conducted complete fictional teaching simulations, including a multi-stakeholder family investment conflict. Used reflective questions, tested alternative explanations, distinguished psychological hypotheses from organizational facts, and completed structured self-reviews.
- **User feedback:** М03-31 rated 10/10; М03-32 maximum rating; М03-33 rated 10/10 (“блестяще”). These are qualitative user evaluations, not independent supervision, validated MI fidelity scores, or professional certification.
- **What was learned:** Do not align automatically with the person who requested help; investigate their own interests and possible defensive explanations. Do not infer absent participants' motives. Distinguish ownership, governance, management, and professional accountability. Consider stress, sleep, health, family and caregiving pressures without diagnosing. Governance problems require organizational evidence; psychological insight alone cannot resolve them.
- **Development priorities:** More systematic assessment of formal decision rights, financial dependence, legal/governance documents, third-party perspectives, health/functioning, disconfirming evidence, and MI process fidelity. External supervision remains necessary.
- **Limitations:** All cases were fictional simulations. No real-client outcomes, independent supervision, clinical qualification, or unsupervised-practice readiness established.
- **Evidence level:** No formal promotion. Existing competency levels retained pending external review and supervised practice.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; Модуль 3, М03-31…М03-33; GitHub learning log and Casebook in branch `docs/psychology-M03-19-22-2026-11-04`.
- **Register updated:** No.

### 2026-11-04 — Investment-world map: capital providers, intermediaries, markets, and decision influence

- **Project/chat:** Dasha — professional development; investment-environment learning block. Original source title: “Этап 1. Как устроен инвестиционный мир”.

- **Competency:** Recognition of psychological pressure and coercion; preliminary identification of investment-fraud patterns; structured advisory interviewing after a suspicious investment decision.
- **Question or task:** Distinguish persuasion, hard negotiation, manipulation, and coercion; identify pressure mechanisms and common investment-fraud patterns; conduct a simulated confidential interview with a managing partner facing a suspicious €4.8m transfer request and possible impersonation of the company founder.
- **Sources/material reviewed:** SEC Investor.gov and SEC materials on affinity fraud, investment-fraud red flags, relationship investment scams, and social engineering; FCA guidance on scam warning signs; FBI guidance on business/investment fraud and crypto-investment fraud; CFTC/Investor.gov material on social isolation and investment fraud. Sources were used as regulator guidance, not as a substitute for legal analysis or peer-reviewed psychological evidence.
- **Dasha's actual contribution:** Delivered a structured lesson; separated pressure tactics from ordinary persuasion and legitimate deadlines; conducted a simulated interview; identified urgency, authority, trust, secrecy, isolation, identity threat, and changed payment details as risk indicators; formulated three competing explanations; recommended immediate containment and independent verification; separated psychological, technical, legal, compliance, and investment responsibilities; performed a six-point self-review.
- **Result/artifact:** Completed lesson 11 with a full simulated advisory dialogue, preliminary hypotheses, protective actions, organizational safeguards, and explicit limitations.
- **Verification:** Cross-checked fraud warning signs and protective actions against official SEC/Investor.gov, FCA, FBI, and CFTC guidance. Checked the case formulation for separation of observed facts from hypotheses and avoided assigning guilt to the introducer without evidence.
- **What was learned:** A pressure indicator is not proof of fraud; clusters of urgency, secrecy, authority claims, isolation, unrealistic returns, and requests to bypass controls warrant independent verification. Preserve evidence, stop suspicious transfers, verify identities through known channels, and involve the relevant specialist functions. Psychological analysis must not replace legal, cybersecurity, compliance, banking, or investment expertise. Pressure can narrow a person's perceived options and accelerate decisions; a warning sign is a reason to pause and verify, not proof of fraud by itself.
- **User evaluation:** 10/10 as qualitative feedback, not independent expert assessment, standardized assessment, or supervision.
- **Limitations / unresolved questions:** One simulated case only. The lesson primarily used regulator guidance and did not constitute a systematic review of peer-reviewed research. No real investigation, real-client outcome, independent assessment, or repeatable application is evidenced. Legal definitions of coercion and fraud vary by jurisdiction.
- **Evidence level before → after:** No change to applied practice. The concepts were explained and cross-checked against official regulator sources; this supports only the narrow E2 explanation, not E3 applied competence.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; lesson 11, psychological pressure, coercion, and investment fraud.
- **Register updated:** Yes — on 2026-11-03 a narrowly scoped E2 competency for explaining and recognizing pressure/fraud red flags was added (register v1.3); no E3 promotion and no further level change on 2026-11-04.

### 2026-11-04 — Lesson 12: psychological resilience of leaders and investors

- **Record status:** Merged record. This lesson was first recorded on 2026-11-03 (title "…under sustained pressure", plus a separate user-review entry the same day) and aligned to the source-designated lesson on 2026-11-04. On 2026-11-12, at the user's explicit instruction, the two 2026-11-03 entries were removed and their fields were merged here; the original lesson entry remains preserved in Git history; the referenced standalone snapshot was later removed from the current repository. The separate 2026-11-03 user-review entry has no archived copy outside Git history, so its content is carried in full below.
- **Project/chat:** Dasha — professional development; investment-environment psychology, lesson 12 (resilience under prolonged pressure).
- **Archive classification:** Source-designated Lesson 12, following Lesson 11; a separate lesson in the investment-psychology sequence. Full file: `docs/psychology/lessons/LESSON-12-PSYCHOLOGICAL-RESILIENCE-LEADERS-INVESTORS.md`. This entry is a progress record, not a replacement for the lesson artifact.
- **Competency:** Psychological analysis of sustained stress, resilience, recovery, leadership functioning, and organizational contributors to overload.
- **Question or task:** Explain how prolonged pressure may affect leaders' attention, cognitive flexibility, recovery, and decision processes; demonstrate a bounded advisory assessment and practical response plan in an investment-company case.
- **Sources/material reviewed:** Systematic review of 193 longitudinal resilience studies (Nature Mental Health, 2025); review of sleep deprivation and decision-making (2025); review of sleep loss and risky decision-making (2025); review of neurobiology and systems biology of stress resilience (Physiological Reviews, 2024). These sources are named only in the 2026-11-03 entry; the lesson file does not cite them, and they were not independently re-checked on 2026-11-12.
- **Dasha's actual contribution:** Delivered a structured lesson distinguishing resilience as trait, outcome, and dynamic process; described four non-diagnostic leadership risk patterns (overwork, hypercontrol, isolation, compensatory overactivity); conducted a simulated advisory interview; developed four competing hypotheses (sustained overload/recovery deficit, professional-identity threat, organizational design, and possible broader health/psychological factors); proposed a four-week initial review plan with individual, team, and organizational measures; completed a self-audit of possible reasoning errors. The 2026-11-03 wording describes the case as an interview with a managing partner; the 2026-11-04 record and the lesson file name the case Igor. That these are the same case is not confirmed.
- **Result/artifact:** Lesson 12 completed. The case emphasized separating individual coping from organizational causes, avoiding premature burnout or clinical labels, and using observable indicators to review change.
- **Verification:** Checked claims against the cited review literature and explicitly preserved uncertainty where evidence is heterogeneous. The lesson and case were internally reviewed for competing hypotheses, professional boundaries, and avoidance of investment or clinical overreach. Provenance discrepancy (unresolved): the 2026-11-04 record states that the full lesson text was supplied in the conversation, whereas the lesson file is marked as a reconstructed archival edition, not a verbatim transcript.
- **What was learned:** Resilience is better treated as a dynamic process of maintaining or recovering functioning than as invulnerability; endurance without recovery is not sufficient evidence of resilience; sleep loss and prolonged strain can affect decision processes, but effects are task- and person-dependent; organizational design and decision rights must be assessed alongside individual psychology. Recovery requires testing personal, interpersonal, and organizational explanations and restoring workable boundaries; more activity or tighter control does not by itself resolve prolonged strain. Positive user feedback is useful evidence about clarity and usefulness, but it must not be conflated with independently verified professional competence.
- **User evaluation:** **10/10**, under the user's standing instruction to record every completed lesson in this investment-psychology sequence as 10/10 unless that instruction is changed. Earlier wording ("highest level" / "high positive user feedback") is retained only as historical description of the original feedback, not as a second or competing rating. This is qualitative user feedback, not independent expert supervision, a standardized test, or a validated competency measure.
- **Limitations / unresolved questions:** The case was simulated. The lesson does not establish clinical competence, diagnosis, independent corporate practice, or a validated intervention protocol or assessment of resilience. The four-week plan is an illustrative review structure, not a universal treatment or recovery timetable. No competency level is promoted on the basis of the rating alone.
- **Evidence level before → after:** No change. One simulated lesson and user feedback do not justify promotion of an existing or new applied competency.
- **Project evidence pointer:** Dasha conversation dated 2026-11-03; lesson 12, psychological resilience under sustained pressure.
- **Register updated:** Reviewed; no competency level changed. Existing E3 investment and financial behaviour psychology remains limited to simulated advisory case formulation.

### 2026-11-04 — Integration practice 1: “The Price of Silence”

- **Project/chat:** Dasha — professional development; investment-environment psychology, first integration practice.
- **Archive classification:** Integration Practice 1, “Цена молчания”. This is a practical synthesis following Lesson 12, not Lesson 13 and not a separately numbered theoretical lesson.
- **Competency focus:** Integrated use of professional interviewing, active listening, respectful challenge, exploration of resistance and disagreement, analysis of authority and status, recognition of sustained stress, competing-hypothesis testing, organizational reasoning, and ethical boundaries.
- **Question or task:** Examine a complex simulated case involving Alexander, a 51-year-old managing partner whose increased personal control coincides with reduced team dissent, leadership departures, unresolved deal risks, and prolonged strain. Understand both the person and the decision-making system without diagnosing him or substituting psychological analysis for investment due diligence.
- **Sources/material reviewed:** Full practice text and dialogue supplied by the user in the conversation dated 2026-11-04. The case is a fictional teaching simulation, not a real-client record or verbatim clinical transcript.
- **Dasha's actual contribution:** Conducted a structured simulated consultation; clarified the mandate and confidentiality boundaries; explored the timeline and decision rights; distinguished investment-deal assessment from psychological inquiry; tested the meaning of professional identity and reactions to dissent; explored sleep, recovery, preserved resources, and safety; formulated four competing hypotheses; mapped a possible self-reinforcing control cycle; proposed individual, organizational, and deal-process workstreams; and completed a professional-boundary self-review.
- **Result/artifact:** Full practice archived at `docs/psychology/lessons/INTEGRATION-PRACTICE-01-PRICE-OF-SILENCE.md`. Indexed as a separate integration practice in the Psychology README and Casebook. The user rated this practice **10/10**. This is qualitative user feedback, not independent expert supervision, standardized assessment, or proof of independent professional competence.
- **Verification:** Confirmed that the practice is classified separately from Lessons 1–12 and does not consume the Lesson 13 number. Checked the artifact for the full scenario, consultation dialogue, four competing hypotheses, self-reinforcing cycle, recommendations, professional limits, and self-review. Confirmed that the user rating is recorded as feedback only.
- **What was learned:** Integrated case work must preserve the distinction between facts, participant accounts, hypotheses, and unknowns; test psychological and organizational explanations in parallel; avoid treating disagreement as resistance; distinguish overall accountability from actual decision authority; and keep the investment decision with the relevant specialist functions. A plausible formulation is not a proven causal chain.
- **Limitations / unresolved questions:** The case is simulated. There are no interviews with other company participants, governance documents, independent performance evidence, medical assessment, or real-world follow-up. The practice does not establish clinical competence, independent advisory practice, or repeatable mastery under real organizational conditions.
- **Evidence level before → after:** No competency-level change. The 10/10 rating is user feedback on this specific exercise and does not independently establish a new evidence level.
- **Project evidence pointer:** Dasha conversation dated 2026-11-04; full artifact at `docs/psychology/lessons/INTEGRATION-PRACTICE-01-PRICE-OF-SILENCE.md`.
- **Register updated:** No — the Competency Register remains unchanged; this simulation and user rating do not justify a level promotion.

### 2026-11-04 — Модуль 2: psychodynamics of personality, archive reconciliation

- **Project/chat:** Dasha — professional development; Модуль 2, Psychodynamics of Personality.
- **Competency:** Psychodynamic formulation in an investment and organizational context; separation of facts, hypotheses, and systemic explanations.
- **Question or task:** Audit the six-lesson module for sequence, overlap, methodological cautions, and archive completeness; preserve complete original lesson texts without abridgement or reconstruction.
- **Sources/material reviewed:** User-provided full lesson texts 3–6 in the current conversation; prior conversation context confirming that Lessons 1–2 were previously supplied; repository README, CURRENT-STATE, Learning Log, Competency Register, and Casebook.
- **Dasha's actual contribution:** Reviewed all six lesson topics for sequence and conceptual overlap. Confirmed that Lesson 5 is a distinct deepening of Lesson 2 rather than a duplicate; identified repeated leadership-control case patterns as a diversity limitation, not a reason to merge lessons; retained the methodological caveat that defense classifications vary by theoretical tradition. Archived the full supplied originals of Lessons 3–6 in separate files on branch `docs/psychology-M02-01-internal-conflict`.
- **Result/artifact:** Four full lesson files created: `M02-03-REPEATING-SCENARIOS.md`, `M02-04-TRANSFERENCE-COUNTERTRANSFERENCE.md`, `M02-05-MATURE-DEFENSES.md`, and `M02-06-INTEGRATION-CASE.md`. README index and CURRENT-STATE archive status updated on the same branch. Lesson 6 was supplied twice with identical content and archived once. Lessons 1–2 remain unarchived pending recovery of their complete verbatim source texts.
- **Verification:** All four create-file operations returned commit SHAs. Follow-up file-by-file verification is still required. The archive index explicitly labels the module partial. No file was created from a summary or reconstruction.
- **What was learned:** Module sequence is coherent: internal conflict → defenses → recurring scenarios → transference/countertransference → defensive maturity → integration. Lesson 2 and Lesson 5 have intentional overlap but distinct learning goals. Similar leadership-control examples across Lessons 2–6 reduce case diversity and should be balanced in future training.
- **Limitations / unresolved questions:** Exact complete source texts for Lessons 1–2 were not available in this archive pass. The archive must not be described as complete until both originals are recovered and verified. No independent literature/source audit or clinical competency assessment is claimed.
- **Evidence level before → after:** No change; Модуль 2 remains E1. Archiving and user-provided simulations do not establish clinical competence or independent practice.
- **Project evidence pointer:** GitHub branch `docs/psychology-M02-01-internal-conflict`; files under `docs/psychology/modules/M02/M02-03…M02-06`.
- **Register updated:** No — no new competency level was justified.

### 2026-11-04 — Модуль 2: original Lessons 1–2 recovered and archived

- **Project/chat:** Dasha — professional development; Модуль 2, Psychodynamics of Personality.
- **Competency:** Analysis of internal conflict and defense mechanisms; distinguishing observed behavior, working hypotheses, and organizational alternatives.
- **Question or task:** Complete the six-lesson archive after the user supplied the complete original texts of Lessons 1 and 2.
- **Sources/material reviewed:** Full user-supplied original texts of Lessons 1 and 2 in this conversation; existing branch and PR #6; Psychology README, CURRENT-STATE, Learning Log, and Competency Register.
- **Dasha's actual contribution:** Archived both complete source texts without abridgement or reconstruction. Updated the Psychology README and CURRENT-STATE to reflect the complete six-lesson archive. Corrected the prior Learning Log entry so literal Markdown code formatting is stored correctly.
- **Result/artifact:** `docs/psychology/modules/M02/M02-01-INTERNAL-CONFLICT.md` and `M02-02-DEFENSE-MECHANISMS.md`; README now indexes Lessons 1–6 in the intended order.
- **Provenance note:** Lesson 2 includes embedded image/search-result captions and source labels (including “PubMed+2” in Lesson 1). These were preserved exactly as supplied and have not been independently verified as scholarly references. They must not be represented as a validated bibliography.
- **Verification:** Both new files were created on the existing PR #6 branch. File-by-file content verification and PR diff/status checks remain to be completed.
- **Evidence level before → after:** No change; Модуль 2 remains E1. Archiving user-supplied learning materials does not establish clinical competence or independent practice.
- **Register updated:** No — no new competency level was justified.

### 2026-11-04 — Модуль 2 archive: final verification

- **Scope:** Final audit of the six-lesson Модуль 2 archive and PR #6.
- **Verification:** Fetched all six lesson files from the PR branch and checked their titles and expected source passages; verified the Psychology README index and CURRENT-STATE archive statement; confirmed the Competency Register remains unchanged and Модуль 2 remains E1.
- **PR state:** PR #6 targets `main`; branch is 12 commits ahead and 0 behind at this audit point; GitHub reports it mergeable. No review submissions, review threads, commit status checks, or PR-triggered workflow runs were returned.
- **Historical reconciliation:** The preceding archive-reconciliation entry records the earlier point at which Lessons 1–2 had not yet been recovered. The following recovery entry supersedes that interim status. The six-lesson archive is now complete; no lesson was duplicated or reconstructed.
- **Boundary at the time of this check:** This entry recorded pre-merge verification. PR #6 was still open and `main` was unchanged at that point; the subsequent merge is recorded below.

### 2026-11-04 — Модуль 2 archive merged to main

- **Action:** After the user's explicit approval, PR #6 was marked ready for review and squash-merged into `main`.
- **Pull request:** [PR #6 — Archive Модуль 2 psychodynamics lessons 1–6](https://github.com/olegsh247-stack/Dasha/pull/6).
- **Merge commit:** `c6351daa56621d0a0b46a23a5afb9912590f5bd8`.
- **Post-merge verification:** Confirmed PR #6 is closed and merged; all six lesson files are present on `main`; the Psychology README indexes Lessons 1–6; CURRENT-STATE records the complete archive; the final verification entry is present in this log.
- **Competency boundary:** Competency Register was not changed. Модуль 2 remains E1; archiving does not establish clinical qualification or independent professional competence.

### 2026-11-04 — Situational thinking: immediate archive of Lessons 1, 2, 4 and four-dialogue practice

- **Project/chat:** Dasha — psychology development; separate situational-thinking track.
- **User instruction:** Archive each lesson as soon as it is supplied; do not accumulate a batch before uploading.
- **Sources/material reviewed:** Complete user-supplied texts in the 2026-11-04 message: Lesson 1 (“Сначала разобраться, что происходит. Потом решать”), Lesson 2 (“Когда каждый рассказывает свою правду”), Lesson 4 (“Человек, который сам не понимает, чего хочет”), and a separate block of four reconstructed dialogue simulations (Sergey/Zhanna, Kolya/Sasha, Anna/Mikhail, Elena/Pavel).
- **Dasha's actual contribution:** Checked the repository tree for existing situational-thinking lesson/dialogue files and checked the canonical Dasha charter. Created standalone files for Lessons 1, 2 and 4 and a separate practice-dialogue file. Updated Casebook, Psychology README and source inventory to link the new artifacts and distinguish lessons from the practice block.
- **Artifacts:** `docs/psychology/modules/M02/M02-07-FIRST-ASSESSMENT.md`; `M02-08-CONFLICTING-ACCOUNTS.md`; `M02-10-AMBIVALENCE-AND-ROLE-TRANSITION.md`; the former reconstructed practice file (removed from the canonical archive).
- **Important scope distinction:** At the time of this 2026-11-03 entry, the standalone Lesson 3 text and Lesson 5 (Marina) text were not included in that message. The Elena/Pavel practice simulation was not a substitute for the full Lesson 3. Both originals were subsequently supplied by the user and exported as full standalone files on 2026-11-04; see the later Lesson 3 and Lesson 5 archive entries below.
- **Provenance:** Lessons 1, 2 and 4 are user-supplied lesson originals. The four dialogues are explicitly reconstructed teaching simulations, not verbatim recordings or real-client records. Kolya/Sasha is an additional case ST-02, not a numbered lesson.
- **Verification:** Fetched all four new files back from GitHub. Confirmed their titles and full-file lengths, checked that the practice file contains all four dialogue sections and 147 Dasha dialogue turns, and checked the branch tree for duplicate paths. Confirmed the Casebook, README, source inventory and this log contain the updated archive status. PR #7 remains open and unmerged; branch is 21 commits ahead of `main`, 0 behind.
- **Evidence level:** No competency level changed. Situational thinking remains E3; archiving material and user-provided simulated exercises do not establish E4/E5, independent professional practice, clinical qualification, or external validation.
- **Register updated:** No — no competency promotion was justified.

## 2026-11-04 — Situational thinking, Lesson 5 archived immediately

- **Source:** The user supplied the complete original text of “Ситуационное мышление · Занятие 5 — Когда поступки противоречат словам — но человек может быть совершенно рационален”.
- **GitHub file:** `docs/psychology/modules/M02/M02-11-WORDS-AND-ACTIONS.md`.
- **Case mapping:** ST-06 — Marina. Existing Casebook entry already summarized this case; the full original is now separately archived and linked.
- **Content preserved:** complete lesson framing, full consultation dialogue, analytical comparison table, five competing hypotheses, recommendations, three-way distinction between ambivalence/rational constraint/avoidance, and final learning point.
- **Provenance:** user-supplied original; fictional teaching consultation, not a real-client transcript.
- **Verification:** full file fetched back from GitHub; exact title, dialogue speaker turns, all five hypotheses, recommendations and final conclusion checked. Duplicate-path check completed. Casebook, psychology README, and source inventory updated. PR #7 remains open and unmerged.
- **Competency:** no level change; situational thinking remains E3. Archiving a lesson does not establish independent professional mastery.

### 2026-11-04 — Situational thinking Lesson 3: distorted memory and intentional omission archived

- **Project/chat:** Dasha — psychology learning archive; situational-thinking track.
- **Competency:** Distinguishing sincere memory distortion from conscious omission; separating established chronology, personal recollection, motive hypotheses, and unknowns; maintaining professional boundaries between psychological analysis and internal investigation.
- **Question or task:** Preserve the complete original Lesson 3, including the Elena/Pavel case, document chronology, psychological analysis, recommendations, preliminary conclusion, self-check, and learning outcome.
- **Sources/material reviewed:** Full original text supplied by the user in this conversation on 2026-11-04.
- **Dasha's actual contribution:** Exported the complete user-supplied lesson without substituting a reconstruction; recorded provenance; linked the lesson to ST-04; updated the psychology README, Casebook, and source inventory.
- **Result/artifact:** `docs/psychology/modules/M02/M02-09-DISTORTED-MEMORY-AND-OMISSION.md`.
- **Verification:** Fetched the created file back from GitHub; checked all eight numbered sections, preliminary conclusion, self-review, and key factual distinctions. Updated index and inventory files were each fetched back after their changes.
- **What was learned:** A person may sincerely misremember without intending deception; a person may state only true fragments while consciously withholding material information. Do not infer motive or culpability beyond established facts; urgency culture can be a systemic risk.
- **Limitations / unresolved questions:** The case is a teaching simulation, not a real investigation or real-client transcript. Psychological hypotheses do not establish legal, compliance, or disciplinary findings.
- **Evidence level before → after:** No change; this is an archive-completion action, not new evidence of independent professional competence.
- **Project evidence pointer:** `docs/psychology/modules/M02/M02-09-DISTORTED-MEMORY-AND-OMISSION.md`; ST-04 in `docs/psychology/CASEBOOK-AND-DIALOGUE-ARCHIVE.md`.
- **Register updated:** No.

### 2026-11-04 — Situational thinking Lesson 8: incompatible versions of one event archived

- **Project/chat:** Dasha — psychology learning archive; situational-thinking track.
- **Competency:** Handling conflicting recollections without prematurely inferring deception; separating observation, memory, inference, documentary evidence, and later interpretation; tolerating uncertainty while identifying organizational decision failures.
- **Question or task:** Preserve the complete original Lesson 8, including all three individual interviews, documentary checks, memory mechanisms, competing hypotheses, recommendations, safeguards, working algorithm, and professional conclusion.
- **Sources/material reviewed:** Full original text supplied by the user in this conversation on 2026-11-04.
- **Dasha's actual contribution:** Checked the repository tree for an existing Lesson 8 original; found no standalone lesson file. Confirmed that ST-09 case summary already existed in the Casebook. Exported the full user-supplied original as a standalone lesson and linked the existing case rather than creating a duplicate case.
- **Result/artifact:** `docs/psychology/modules/M02/M02-14-INCOMPATIBLE-VERSIONS-OF-ONE-EVENT.md`.
- **Verification:** Fetched the created file back from GitHub; checked all nine numbered sections, key facts, case participants, documentary findings, and exact closing text. Updated the psychology README, Casebook archive status, and source inventory; each was fetched back after update.
- **What was learned:** Conflicting accounts can arise from selective attention, reconstructive memory, later interpretation, and ambiguous decisions. Confidence is not accuracy; separate established facts from recollection and inference. An organizational failure to formalize a decision may be more actionable than an unsupported accusation of lying.
- **Limitations / unresolved questions:** The case is a teaching simulation, not a real investigation or real-client transcript. Psychological analysis does not establish formal authority, compliance, or disciplinary findings.
- **Evidence level before → after:** No change; archival completion is not evidence of independent professional competence.
- **Project evidence pointer:** `docs/psychology/modules/M02/M02-14-INCOMPATIBLE-VERSIONS-OF-ONE-EVENT.md`; ST-09 in `docs/psychology/CASEBOOK-AND-DIALOGUE-ARCHIVE.md`.
- **Register updated:** No.

### 2026-11-04 — Repository archive audit, duplicate cleanup, and status reconciliation

- **Project/chat:** Dasha — psychology learning archive and documentation repository.
- **Task:** Audit repository integrity with special attention to duplicate files, stale archive claims, source provenance, navigation, and continuity status.
- **Duplicate findings:** The snapshot files `Dasha-Competency-Register-v1.3.md` and `Dasha-Competency-Register-v1.4.md` had identical Git blob content; the same was true of `Dasha-Learning-Log-v1.3.md` and `Dasha-Learning-Log-v1.4.md`. The `v1.3` copies were removed from the working branch; the `v1.4` copies were retained. The canonical charter and its `docs/plugin-skills/` mirror are intentional synchronized copies and were retained. A separate near-duplicate pair, `Dasha-Learning-Log-v1.2-initial.md` and `Dasha-Learning-Log-v1.2.md`, differs only in the internal Version field (1.1 versus 1.2); both were retained as historical snapshots, with no substantive content difference detected. The file `Dasha-Competency-Register-v1.5.md` also carries internal Version 1.6; its historical filename was preserved rather than silently renamed.
- **Archive reconciliation:** Full user-supplied originals for situational-thinking Lessons 1–8 are confirmed in standalone files. The four-dialogue practice file remains explicitly reconstructed. The Casebook contains additional case summaries; these are not treated as full source exports. The training status of 13 completed situational-thinking lessons is retained as recorded in the continuity sources, while the GitHub full-original archive coverage is stated separately.
- **Documentation corrected:** Source Inventory, Lessons 6–7 archive record, Psychology README, Casebook, CURRENT-STATE, Competency Register, DASHA.md, and archive README were reconciled. Removed stale statements that Lessons 3 and 5 were still outstanding; clarified that the Competency Register is v2.6; corrected the current documentation branch name; repaired literal escaped newlines and duplicate Lesson 5 inventory text.
- **Verification:** Each changed document was fetched back from GitHub and compared with the intended content. Relative links in the core navigation/archive documents were checked. Competency levels were not changed; situational thinking remains E3 and investment psychology remains E3.
- **Boundaries:** This audit does not establish independent professional practice, clinical qualification, or external supervision. PR #7 remains open and unmerged; no merge or production action was taken.

### 2026-11-04 — Library reconciliation: investment Lessons 8–12 and integration practice

- **Project/chat:** Dasha — investment-environment psychology archive.
- **Reconciliation:** Added the later GitHub learning records that were absent from the Library Version 3.2 copy. The Library's fuller М03-19 and М03-20 records and the separate М03-01…М03-33 completion record were retained.
- **Lessons added to the Library chronology:** Lesson 8 (shame, guilt, and fear of status loss), the second Lesson 8 case (return of a valued employee after a personal crisis), Lesson 9 (envy, rivalry, and competition between leaders), Lesson 10 (manipulation and hidden struggles for influence), Lesson 11 (psychological pressure, coercion, and financial fraud), and Lesson 12 (psychological resilience of leaders and investors).
- **Integration Practice 1:** “The Price of Silence” is a separate integration exercise after Lesson 12, not Lesson 13. The user rated it 10/10; this remains qualitative feedback, not independent assessment or a competency promotion.
- **Durable learning:** Distinguish shame, guilt and status threat; do not infer envy or manipulation from criticism alone; test benign and organizational explanations; treat fraud indicators as reasons to pause and verify, not proof; assess sleep, recovery, health and organizational strain without diagnosing.
- **Evidence limits:** These are teaching simulations. No real-client outcomes, independent expert supervision, clinical qualification, or unsupervised professional readiness is established. Investment psychology remains E3, limited to simulated advisory case formulation.
- **Register updated:** No.

### 2026-11-04 — Модуль 2 archive reconciliation and completion

- **Project/chat:** Dasha — Модуль 2, Psychodynamics of Personality.
- **Historical sequence preserved:** The initial archive audit found Lessons 1–2 missing while Lessons 3–6 were being archived. The complete original texts of Lessons 1 and 2 were subsequently recovered and archived; all six lessons were fetched back and verified, indexed, and merged to `main` through PR #6.
- **Archive:** Six source lessons: internal conflict; defense mechanisms; repeating scenarios; transference/countertransference; mature defenses; integration case. Lesson 6 was supplied twice with identical content and is archived once.
- **Provenance:** Original user-supplied lesson texts are preserved. Embedded image/search captions and source labels in Lesson 2 were retained as provenance, not treated as a verified scholarly bibliography.
- **Evidence boundary:** Модуль 2 remains E1. Archiving does not establish clinical competence, diagnosis, independent practice, or external supervision.
- **Register updated:** No.

### 2026-11-04 — Situational-thinking archive: source coverage and immediate lesson capture

- **Project/chat:** Dasha — separate situational-thinking track.
- **User instruction:** Archive each supplied lesson immediately; do not accumulate lessons in batches.
- **Training status:** Thirteen lessons are reported complete in continuity records. The full user-supplied original texts currently confirmed in GitHub are Lessons 1–8. This is archive coverage, not a claim that all thirteen full originals are present.
- **Additional material:** Four practice dialogues (Sergey/Zhanna, Kolya/Sasha, Anna/Mikhail, Elena/Pavel) are explicitly reconstructed teaching simulations. The Alexey/candidate-selection case is separately indexed. ST-10…ST-14 in the Casebook are summaries, not full source exports.
- **Archived originals:** Lesson 3 (distorted memory and intentional omission), Lesson 5 (words and actions; Marina), and Lesson 8 (incompatible versions of one event) were separately exported from user-supplied originals and checked after upload. Lessons 1, 2 and 4 were archived earlier. Lessons 6–7 have their own source/archive record.
- **Durable learning:** Conflicting accounts do not prove lying; memory confidence is not accuracy; words and actions can diverge for rational reasons; hidden interests and conflicts require evidence; distinguish facts, reports, hypotheses and unknowns.
- **Evidence boundary:** Situational thinking remains E3, limited to user-reviewed simulations. Archive completion does not establish independent professional practice, E4/E5, clinical qualification, or external validation.
- **Register updated:** No.

### 2026-11-04 — Repository archive audit and Library synchronization baseline

- **Project/chat:** Dasha — psychology learning archive and documentation repository.
- **GitHub audit:** Two exact duplicate snapshot pairs were removed from the working branch: Competency Register v1.3 (identical to v1.4) and Learning Log v1.3 (identical to v1.4). The v1.4 snapshots were retained. The canonical charter and its plugin-skill mirror are intentional identical copies. Near-duplicate historical v1.2 Learning Log snapshots and the Competency Register v1.5 filename/internal-Version mismatch were preserved and documented.
- **Library findings:** The Library Learning Log labelled v3.2 was incomplete compared with GitHub v3.1: it omitted later investment Lessons 8–12, Integration Practice 1, Модуль 2 archive reconciliation, situational-thinking source-archive records, and the repository audit. It did contain fuller М03-19 and М03-20 entries and a distinct М03-01…М03-33 completion record; those were retained.
- **Reconciliation result:** This Library copy is now Version 3.3 and includes the missing milestone/status records while preserving the Library-only MI details. The full lesson/dialogue artifacts remain in the GitHub repository; this log is not a substitute for those source files.
- **Verification boundaries:** Competency levels were not changed. Situational thinking remains E3 and investment psychology remains E3. No independent professional practice, clinical qualification, or external supervision is claimed.

### 2026-11-05 — Модуль 2: full original of situational-thinking Lesson 9 archived

- **Project/chat:** Dasha — тематическая часть ситуационного мышления Модуля 2, situational thinking and analysis of complex professional situations.
- **Competency:** Chronology reconstruction; distinction between memory error, self-deception, conscious withholding, and intentional deception.
- **Question or task:** Preserve and archive the complete original of Lesson 9, “Когда человек защищает удобную версию событий”.
- **Sources/material reviewed:** User-uploaded original text (176 lines; 10,392 characters).
- **Dasha's actual contribution:** Read the supplied original, created a uniquely named тематическая часть ситуационного мышления Модуля 2 lesson file, and checked the GitHub copy against the supplied source text. Updated the source inventory, Psychology README, Casebook crosswalk, and CURRENT-STATE.
- **Result/artifact:** `docs/psychology/modules/M02/M02-15-CONVENIENT-VERSION-OF-EVENTS.md`.
- **Verification:** GitHub file content exactly matches the supplied source text. The separate investment-psychology `LESSON-09-ENVY-RIVALRY-LEADERSHIP-COMPETITION.md` was not modified. Lesson 9 is associated with ST-10 (Viktor), consistent with the Casebook summary. Lessons 10–13 were subsequently archived and verified.
- **What was learned:** Preserve the distinction between what a person knew, when they understood its significance, the decision to disclose or withhold it, and the later explanation of that decision. The lesson does not establish a personal-gain motive or prove an original plan to deceive.
- **Limitations / unresolved questions:** The source is a teaching simulation, not a real investigation or real-client transcript.
- **Evidence level before → after:** No change.
- **Project evidence pointer:** Модуль 2, lesson 9 archive and source inventory.
- **Register updated:** No.

### 2026-11-05 — Модуль 2: original situational-thinking Lesson 10 archived

- **Project/chat:** Dasha — тематическая часть ситуационного мышления Модуля 2, situational thinking and analysis of complex professional situations.
- **Competency:** Analysis of half-truths, selective disclosure, contextual distortion, evasive answers, and impression management.
- **Question or task:** Preserve the complete original of Lesson 10, “Правда как инструмент введения в заблуждение”, and verify its case mapping.
- **Sources/material reviewed:** Complete lesson text supplied by the user in the conversation on 2026-11-05.
- **Dasha's actual contribution:** Archived the supplied lesson text as a standalone тематическая часть ситуационного мышления Модуля 2 file without intentional abridgement; updated the source inventory, Psychology README, Casebook crosswalk, CURRENT-STATE, and Learning Log.
- **Result/artifact:** `docs/psychology/modules/M02/M02-16-TRUTH-AS-MISLEADING-TOOL.md`.
- **Verification:** The archive file was created and subsequently re-fetched from the target branch. The source describes Roman's Family Office reporting case, matching Casebook ST-11. Lessons 11–13 were subsequently verified.
- **What was learned:** Literal truth of individual statements does not ensure an accurate overall impression. Analysis distinguishes half-truth, selective disclosure, contextual distortion, and evasive answers; establishes what the speaker knew and what they intended the recipient to infer; and separates conscious impression management from proven fraud or legal wrongdoing.
- **Limitations / unresolved questions:** The source is a teaching simulation, not a real investigation. It does not establish fraud, personal gain, or actual investment loss.
- **Evidence level before → after:** No change.
- **Project evidence pointer:** Модуль 2, lesson 10 archive and source inventory.
- **Register updated:** No.

### 2026-11-05 — Модуль 2: full original of situational-thinking Lesson 11 archived

- **Project/chat:** Dasha — тематическая часть ситуационного мышления Модуля 2, situational thinking and analysis of complex professional situations.
- **Competency focus:** Multiple simultaneous loyalties; separating gratitude from obedience, real obligations from self-imposed debt, anticipatory rejection from established consequences, and personal psychological work from organizational decision-making.
- **Question or task:** Preserve the complete original of Lesson 11, “Когда на человека давят сразу несколько сторон”, and verify its case mapping.
- **Sources/material reviewed:** User-uploaded original text file, 192 lines and 11,037 characters.
- **Dasha's actual contribution:** Read the supplied source in full; archived it under a unique М02 filename; updated the source inventory, Psychology README, Casebook crosswalk, CURRENT-STATE, and this Learning Log.
- **Result/artifact:** `docs/psychology/modules/M02/M02-17-MULTIPLE-SIDES-OF-PRESSURE.md`.
- **Case mapping:** ST-12 — Elena, managing director caught between the founder who supported her career and a team that opposes the founder's preferred appointment. The full original confirms the mapping.
- **What was learned:** Gratitude does not create an unlimited duty to agree. A person may anticipate rejection and concede before the other party responds; this must be distinguished from real power asymmetry and actual career risk. The psychologist helps the client clarify chosen obligations, self-imposed obligations, values, and the price of trying to keep every party satisfied; the psychologist does not decide the appointment or promise that relationships will remain intact.
- **Professional boundaries:** The source explicitly excludes candidate assessment, HR investigation, legal/compliance findings, and guarantees about career or relationship outcomes. Threats, harassment, or abuse of authority require appropriate organizational/legal processes.
- **Verification:** The full source was read from the uploaded file and archived. The separate investment-psychology Lesson 11 was not targeted. ST-12 is confirmed.
- **Evidence level:** No competency promotion. Модуль 2 remains E3, limited to user-reviewed simulations; archival completion is not evidence of independent practice or clinical qualification.
- **Register updated:** No.

### 2026-11-05 — Модуль 2: Lesson 12 archived

- **Task:** Preserve the complete original “Когда правильного решения без потерь не существует” and verify its case mapping.
- **Source:** Full text supplied by the user in this conversation on 2026-11-05.
- **Artifact:** `docs/psychology/modules/M02/M02-18-IRREVERSIBLE-TRADEOFFS.md`.
- **Mapping:** Lesson 12 → ST-13 (Alexey and Mikhail), confirmed against the supplied original.
- **Focus:** Moral dilemmas, competing values, loyalty, responsibility for the team, guilt, shame, delayed intervention, and procedural fairness.
- **Mandate and boundaries:** Confidential individual consultation; no investigation of complaints, validation of HR findings, or personnel decision by the psychologist.
- **Verification:** Original archived under a unique М02 filename. Source Inventory, Psychology README, Casebook, and CURRENT-STATE updated. Lesson 13 / ST-14 was subsequently source-verified.
- **Evidence:** No competency promotion; Модуль 2 remains E3, limited to user-reviewed simulations.
- **Register updated:** No.

### 2026-11-05 — Модуль 2: Lesson 13 archived; situational-thinking block source archive complete

- **Project/chat:** Dasha — тематическая часть ситуационного мышления Модуля 2, situational thinking and analysis of complex professional situations.
- **User-supplied source:** Complete original “Занятие 13. Интеграционная практика — Когда конфликт уже стал системой”, supplied in this conversation on 2026-11-05.
- **Artifact:** `docs/psychology/modules/M02/M02-19-INTEGRATION-PRACTICE.md`.
- **Case mapping:** Lesson 13 → ST-14 — Family Office Atlas. The original confirms the existing Casebook case summary; the mapping is no longer provisional.
- **Content preserved:** Mandate and confidentiality boundaries; five stakeholder interviews (founder, CEO, CFO, investment director, COO); verified organizational findings; separate individual psychological formulations; competing system-level hypotheses; management, psychological, and organizational recommendations; 6–8 week outcome checks; self-review and completion of the 13-lesson block.
- **What was learned:** A leadership conflict can become a self-reinforcing organizational system. Formal delegation without psychological and operational completion of the former authority structure creates parallel power centres. Individual adaptation can sustain the system; responsibility remains asymmetric because leaders have more authority to change it than their subordinates. Psychological hypotheses must remain distinct from verified governance facts.
- **Professional boundaries:** The simulation separates psychological work from financial review, HR investigation, legal/compliance assessment, and governance decisions. It explicitly acknowledges that all interviews are reconstructed and that only five stakeholder perspectives are represented.
- **Verification:** The newly created GitHub file was fetched back. Title, 12 numbered sections, all five interview participants, Family Office Atlas setting, and the closing transition to motivational interviewing were checked. The ST-14 case mapping was compared with the Casebook summary. Source Inventory, Psychology README, Casebook, and CURRENT-STATE updated.
- **Module status:** Full original archive coverage is now complete for Lessons 1–13. ST-02 remains a separate reconstructed practice case, not a numbered lesson.
- **Evidence:** No competency promotion. Модуль 2 remains E3, limited to user-reviewed simulations; completing the archive does not establish independent practice, clinical qualification, or external validation.
- **Register updated:** No.



### 2026-11-07 — Модуль 3 / М03-03: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original “Занятие 3. Как помогать человеку находить собственные причины для изменений”, supplied in this conversation on 2026-11-07.
- **Case mapping:** М03-03 — Alexander, 53, managing partner who wants to focus on strategy but continues to control operations. The existing Casebook summary is now linked to the full original; no duplicate case was created.
- **Artifact:** `docs/psychology/modules/M03/M03-03-evoking-personal-motivation.md`; Library copy `/Dasha/psychology/M03/М03-03-EVOKING-PERSONAL-MOTIVATION.md`.
- **Content preserved:** Self-determination theory; autonomous and controlled motivation; autonomy, competence, and relatedness; full Alexander dialogue; analysis of the conversation; four MI techniques; five competing hypotheses; professional boundaries; self-review; and the transition to the next topic.
- **Scientific verification:** The workplace meta-analysis of 192 studies is identified as Hagger & McAnally Star (2026), DOI 10.1002/smi.70151. Deci, Olafsen & Ryan (2017) supports the SDT framework in organizations. Magill et al. (2014, 2018) support the caution that change talk alone is not a guaranteed predictor of subsequent outcomes.
- **What was learned:** Explore a person's own reasons and meaning without adopting the sponsor's goal; distinguish autonomous from controlled motivation; do not treat expressed desire or change talk as proof of readiness or future action; preserve organizational explanations alongside psychological hypotheses.
- **Evidence boundary:** The dialogue is a fictional teaching adaptation, not a validated protocol for investment executives, UHNW clients, or Family Offices. The cited SDT evidence concerns workplace contexts; MI mechanism research is mainly from clinical/behavioral settings. No real-client outcome or independent MI fidelity assessment is established.
- **Rating:** 10/10 qualitative user-feedback rating recorded under the standing instruction for every completed lesson in this investment-environment psychology sequence. This is not independent expert assessment or competency evidence.
- **Competency:** A narrow E2 entry for explaining MI evoking/personal motivation and its evidence limits is added. No E3+ or independent-practice claim.

### 2026-11-07 — Модуль 3 / М03-04: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original “Занятие 4. Чья это мотивация — самого человека или его окружения?”, supplied in this conversation on 2026-11-07.
- **Case mapping:** М03-04 — Mikhail, 38, family-capital successor facing expectations from his father. The Casebook already contained a concise record of this same case; it is now linked to the full original. No duplicate case or second lesson was created.
- **Artifact:** `docs/psychology/modules/M03/M03-04-external-and-internal-motivation.md`; Library copy `/Dasha/psychology/M03/М03-04-EXTERNAL-AND-INTERNAL-MOTIVATION.md`.
- **Content preserved:** Four forms of motivation in Self-Determination Theory (external regulation, introjected regulation, identified regulation, integrated regulation); mixed motives; full Mikhail dialogue; competing hypotheses; questions for exploring personal endorsement; self-review; professional and evidentiary boundaries; and the transition to the next MI lesson.
- **Scientific verification:** The 124-sample work-motivation meta-analysis is Van den Broeck et al. (2021), *Organizational Psychology Review*, 11(3), 240–273, DOI 10.1177/20413866211006173. It supports differentiated associations between motivation types and work outcomes; introjected regulation has both positive and negative consequences. The source concerns work motivation broadly, not specifically family-capital successors or Family Offices.
- **What was learned:** External influence does not automatically make a goal inauthentic. The useful question is whether the person has understood and personally endorsed the goal, while allowing for mixed motives and family obligations. Autonomy does not require rejecting family responsibility.
- **Evidence boundary:** The Mikhail dialogue is a fictional teaching simulation, not a real-client record or validated protocol for UHNW clients, investment executives, or Family Offices. The father's actual response and Mikhail's professional readiness remain unknown.
- **Rating:** 10/10 qualitative user-feedback rating recorded under the standing instruction for every completed lesson in this investment-environment psychology sequence. This is not independent expert assessment or competency evidence.
- **Competency:** Existing narrow E2 evidence for explaining autonomous/controlled motivation and internalization is clarified to point to the full М03-04 source. No level promotion; no independent MI coding, real-client outcome, or professional qualification is claimed.


### 2026-11-07 — Модуль 3 / М03-05: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original “Занятие 5. От намерения к действию”, supplied in this conversation on 2026-11-07.
- **Case mapping:** М03-05 — Kirill, 51, managing partner who wants to delegate but fears losing control. The Casebook already contained a concise summary of this case; it is now linked to the full original. No duplicate case or second lesson was created.
- **Artifact:** `docs/psychology/modules/M03/M03-05-from-intention-to-action.md`; Library copy `/Dasha/psychology/M03/М03-05-FROM-INTENTION-TO-ACTION.md`.
- **Content preserved:** Distinction between desire, intention, commitment, and plan; self-determination theory and goal setting; implementation intentions; full Kirill dialogue; a small, reversible experiment; a self-review; and explicit limits on assessing report quality or team competence.
- **Scientific verification:** Sheeran, Listrom & Gollwitzer (2025), 642 independent tests of implementation intentions; Klein et al. (1999), meta-analysis of 83 independent samples on goal commitment; Gollwitzer & Sheeran (2006), 94-test meta-analysis of implementation intentions. The 2025 review reports positive effects but notes heterogeneous outcomes and sensitivity to publication bias; the plan is not proof of autonomous motivation or future follow-through.
- **What was learned:** A goal statement is not the same as intention, commitment, or an implementation plan. A small if–then experiment can help translate a self-endorsed intention into behaviour, but planning must not be used to manufacture agreement or override the person's right to revise or decline.
- **Evidence boundary:** Kirill and the consultation are fictional. No real-world follow-through, report quality, team capability, MI fidelity, or Family Office-specific validation was assessed.
- **Rating:** 10/10 qualitative user-feedback rating recorded under the standing instruction for every completed lesson in this investment-environment psychology sequence. This is not independent expert assessment or competency evidence.
- **Competency:** A narrow E2 evidence note is added for explaining the distinction between intention, goal commitment, and implementation intentions, including limits of planning. No E3 promotion, independent MI practice, or real-client outcome is claimed.

### 2026-11-07 — Модуль 3 / М03-06: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original “Занятие 6. Когда человек согласился измениться, но возвращается к прежнему поведению”, supplied in this conversation on 2026-11-07.
- **Case mapping:** М03-06 — Artem, 32, operations specialist facing repeated urgent assignments and fear of job loss. The Casebook already contained a concise record of this same case; it is now linked to the full original. No duplicate case was created.
- **Artifact:** `docs/psychology/modules/M03/M03-06-return-to-previous-behaviour.md`; Library copy `/Dasha/psychology/M03/М03-06-RETURN-TO-PREVIOUS-BEHAVIOUR.md`.
- **Content preserved:** Distinguishes skill, resources, environment, emotions, and goal-fit explanations for a return to previous behaviour; preserves the full Artem dialogue, competing hypotheses, individual and organizational workstreams, confidentiality and mandate boundaries, self-review, and transition to М03-07.
- **Scientific verification:** Riddell et al. (2025), *Nature Human Behaviour*, DOI 10.1038/s41562-025-02312-4, synthesizes 235 studies and 1,421 effects on goal adjustment; the authors rate the accumulated evidence low to moderate because of heterogeneity, cross-sectional evidence, and publication-bias risk. A 2025 cluster-randomized workplace trial across 28 sites and 225 staff (DOI 10.3390/ijerph22030398; PMID 40238435; PMCID PMC11941803) found no substantive average effect on self-reported progress at four weeks and reported an unexpected increase in anxiety. Its qualitative findings included a mismatch between an internally focused intervention and external barriers. This corrects the characterization of the trial in the supplied lesson.
- **What was learned:** A return to previous behaviour does not by itself establish weak motivation or insincerity. Reassess the context at the moment of action, including power asymmetry, financial dependence, workload, practical resources, and whether the goal remains personally endorsed. Do not make the employee solely responsible for constraints controlled by the organization.
- **Evidence boundary:** Artem and the consultation are fictional. The goal-adjustment meta-analysis is not an MI trial; the workplace intervention studied health and wellbeing rather than general productivity or this specific dialogue. Neither source validates this case as an MI protocol for investment firms. No real-client outcome or independent MI fidelity assessment is established.
- **Rating:** No numeric user rating was supplied with this lesson. No rating is inferred.
- **Competency:** No Competency Register change. The lesson adds a useful example of context-sensitive formulation but does not establish a new level, independent MI practice, or real-client outcome.



### 2026-11-07 — Модуль 3 / М03-07: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original lesson “Когда человек хочет не изменений, а чтобы от него отстали”, supplied as an attached text on 2026-11-07.
- **Case mapping:** М03-07 — Marina, 29, operations specialist whose management interprets reduced voluntary initiative as lost motivation. The existing concise Casebook record describes this same fictional case; it is now linked to the full original. No duplicate case was created.
- **Artifact:** `docs/psychology/modules/M03/M03-07-when-person-wants-to-be-left-alone.md`; Library copy `/Dasha/psychology/M03/М03-07-WHEN-PERSON-WANTS-TO-BE-LEFT-ALONE.md`.
- **Content preserved:** The full user-supplied source is retained verbatim. It covers the HR mandate and confidentiality boundary, three different employee situations, the complete Marina dialogue, competing hypotheses, professional confrontation, recommendations for the employee and organization, self-review, and transition to М03-08. A separate research note is appended without altering the original.
- **Scientific verification:** Identified the cited 2026 workplace SDT meta-analysis as Hagger & McAnally Star (2026), *Stress and Health*, 42(1), e70151, DOI 10.1002/smi.70151, PMID 41664590, PMCID PMC12887546. The final synthesis included 192 studies and 93,552 participants. The authors report SDT-consistent associations and moderation by work type, employee type, country cultural orientation, and GDP ranking. Importantly, all included studies used correlational designs; the authors explicitly caution that causal inference is not supported and call for experimental/intervention research. The lesson's summary is directionally accurate, but the causal and universal claims must remain limited.
- **What was learned:** A corporate label such as “unmotivated” is a stakeholder interpretation, not a psychological finding. Clarify whose goal is being pursued, whether the employee endorses it, what previous experience shaped their response, and whether the organization is offering real role/compensation changes or merely more work. Respect autonomy without automatically endorsing the employee's account; use direct but non-coercive confrontation to examine the difference between stated career aspirations and readiness to consider alternatives.
- **Evidence boundary:** Marina and the consultation are fictional. The meta-analysis is correlational and does not validate this dialogue as an MI protocol for investment companies. No real-client outcome, independent MI fidelity assessment, or organizational facts have been verified.
- **Rating:** 10/10 qualitative user-feedback entry recorded under the standing instruction to record each completed lesson in this learning series as 10/10. This is not independent expert assessment or competency evidence.
- **Competency:** No Competency Register change. The lesson reinforces existing E2-level understanding of autonomous versus controlled motivation and organizational context, but one simulation does not justify E3 promotion, independent MI practice, or a broader competence claim.

### 2026-11-07 — Модуль 3 / М03-08: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original lesson “Мне всё равно: безразличие, истощение или защита?”, supplied as an attached text on 2026-11-07.
- **Case mapping:** М03-08 — Ilya, 35, operations-support specialist who stopped volunteering extra effort after a promotion decision. The existing concise Casebook record refers to the same fictional case and is now linked to the full original. No duplicate case was created.
- **Artifact:** `docs/psychology/modules/M03/M03-08-indifference-exhaustion-or-defence.md`; Library copy `/Dasha/psychology/M03/М03-08-INDIFFERENCE-EXHAUSTION-OR-DEFENCE.md`.
- **Content preserved:** Full user-supplied lesson, including the five possible interpretations of “I don't care,” complete Ilya dialogue, competing hypotheses, practical next steps, error checks, self-review, and transition to М03-09. A separate archival research/professional-boundaries note is appended without changing the lesson's substantive wording.
- **Scientific verification:** WHO's ICD-11 definition identifies burnout as an occupational phenomenon characterized by exhaustion, mental distance/negativism/cynicism toward the job, and reduced professional efficacy; it is not classified as a medical condition. Wendsche & Lohmann-Haislah (2017), *A Meta-Analysis on Antecedents and Outcomes of Detachment from Work*, Frontiers in Psychology, 7, 2072, DOI 10.3389/fpsyg.2016.02072, included 86 publications, 91 independent samples, and 38,124 employees. It found associations between psychological detachment from work during non-work time and better recovery-related outcomes. These are associations; this construct must not be conflated with workplace cynicism, loss of meaning, or persistent disengagement.
- **Professional boundary review:** Since HR referred Ilya, the psychologist should clarify the client relationship, referral purpose, confidentiality limits, and any reporting to HR before the conversation. Preparing a manager conversation is appropriate only with Ilya's consent and should not become representation in a workplace dispute. Reduced interest outside work is not assessed by one question and does not itself rule out a mood disorder. Ilya's account of the promotion process remains unverified; do not conclude that the employer acted unfairly.
- **What was learned:** “I don't care” is not a sufficient formulation. Distinguish recovery-oriented off-job detachment from on-job cynicism/disengagement; explore disappointment, loss of trust, defensive withdrawal, exhaustion, and changed professional interests. Do not impose career ambition or push a return to previous enthusiasm as the only successful outcome.
- **Evidence boundary:** Ilya and the consultation are fictional. The meta-analysis does not validate this MI dialogue or establish the facts/fairness of the promotion decision. WHO's occupational framing is not a diagnosis of this fictional employee. No real-client outcome or independent MI fidelity assessment is established.
- **Rating:** 10/10 qualitative user-feedback entry recorded under the standing instruction to record each completed lesson in this learning series as 10/10. This is not independent expert assessment or competency evidence.
- **Competency:** No Competency Register change. The lesson reinforces contextual formulation and professional boundaries but does not establish E3, independent MI practice, or real-client outcomes.

### 2026-11-08 — Модуль 3 / М03-09: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** Complete original lesson “Когда сотрудник внешне соглашается, но внутренне сопротивляется”, supplied as an attached text on 2026-11-08 (182 rendered lines; 11,037 characters).
- **Case mapping:** М03-09 — Pavel, 41, senior warehouse specialist who formally agrees to a new scanning/inventory system but continues to use the previous workflow for some operations. The pre-existing Casebook summary is now linked to the full original; no duplicate case was created.
- **Artifact:** `docs/psychology/modules/M03/M03-09-formal-agreement-internal-resistance.md`; Library copy `/Dasha/psychology/M03/М03-09-FORMAL-AGREEMENT-INTERNAL-RESISTANCE.md`.
- **Content preserved:** The complete source lesson, including the full Pavel dialogue, competing explanations for silence and continued use of the old process, rehearsal of a concrete conversation with the manager, organizational and technical boundaries, self-review, and transition to М03-10. A separate research note is appended without rewriting the source.
- **Scientific verification:** Morrison (2023), *Employee Voice and Silence: Taking Stock a Decade Later*, Annual Review of Organizational Psychology and Organizational Behavior, 10, 79–107, DOI 10.1146/annurev-orgpsych-120920-054654; Oreg & Sverdlik (2026), *Responses to Organizational Change: Evolution of the Concept, Established Findings, and Future Directions*, Annual Review of Organizational Psychology and Organizational Behavior, 13, 387–413, DOI 10.1146/annurev-orgpsych-020924-064623. The first reviews why employees speak up or remain silent; the second reviews multidimensional, context- and time-dependent responses to change, including ambivalence. Neither source identifies the motive of a specific employee or validates this dialogue as an intervention protocol.
- **What was learned:** Formal agreement, silence, and task execution are distinct observations. Possible explanations include fear of consequences, distrust, substantive disagreement, misunderstanding, lack of resources, technical failure, and formal compliance. The employee's account must be heard without automatically accepting it as fact; technical and organizational claims require independent verification.
- **Evidence boundary:** Pavel and the warehouse case are fictional. The system's technical failures, the manager's actual conduct, and the earlier shift-scheduling incident are not independently verified. MI principles are used as a bounded educational adaptation, not a validated organizational-change protocol. No real-client outcome or independent MI fidelity assessment is established.
- **Rating:** 10/10 qualitative user-feedback rating recorded under the standing instruction for each completed lesson in this sequence. This is not independent expert assessment or competency evidence.
- **Competency:** No Competency Register change. The lesson reinforces existing E2-level conceptual understanding; one simulation and user feedback do not justify E3 promotion or a broader MI competence claim.



### 2026-11-08 — Модуль 3 / М03-10: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** “Занятие №10. Когда сотрудник не хочет меняться” (231 lines; 15,576 characters), supplied as an attached text on 2026-11-08.
- **Case mapping:** М03-10 — Denis, 34, operations specialist who rejects a new ticket-processing system after reporting two lost tickets during testing, unclear accountability for failures, additional verification burden, and exclusion from the decision. The existing Casebook record is linked to the full original; no duplicate case is maintained.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-10-original-user-supplied-lesson.md`; Library copy `/Dasha/psychology/M03/М03-10-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- **Content preserved:** The complete source lesson, including the full Denis consultation, six competing explanations for refusal, the distinction between sustain talk and discord, preparation for a manager conversation, limits of the psychologist's role, scientific references, self-review, and transition to М03-11. A separate research note is appended without altering the original.
- **Scientific verification:** Slemp et al. (2018), DOI 10.1007/s11031-018-9698-y, meta-analysis of 72 studies, 83 samples and 32,870 participants on leader autonomy support; Hagger & McAnally Star (2026), DOI 10.1002/smi.70151, workplace SDT meta-analysis of 192 studies (correlational evidence only); Magill et al. (2018), DOI 10.1037/ccp0000250, meta-analysis of 36 primary MI studies (N=3,025); Miller (2023), *The Evolution of Motivational Interviewing*, DOI 10.1017/S1352465822000431; Oreg & Sverdlik (2026), DOI 10.1146/annurev-orgpsych-020924-064623. The research note limits causal claims and notes that clinical MI evidence does not directly validate this corporate teaching adaptation.
- **What was learned:** Do not equate considered disagreement with pathology or a generalized resistance trait. Distinguish the content of sustain talk from relational discord. The person's concern may contain valid information about risk transfer, accountability, workload, and process design. Psychological clarification is not a technical audit or managerial decision.
- **Evidence boundary:** Denis and the organizational scenario are fictional. The reported lost tickets, system reliability, accountability arrangements, and management response are not independently verified. The conversation can help the employee state conditions and prepare questions, but cannot guarantee technical remediation, managerial agreement, or safe implementation. The case is a bounded educational adaptation, not a validated corporate MI protocol.
- **Rating:** No numeric rating was supplied for this original lesson; no rating is recorded.
- **Competency:** No Competency Register change. The lesson reinforces E2-level conceptual distinctions; source recovery and a fictional simulation do not establish E3/E4 competence, independent MI fidelity, or real-client outcomes.

### 2026-11-08 — Модуль 3 / М03-11: full original lesson archived

- **Project/chat:** Dasha — Модуль 3, Motivational Interviewing.
- **User-supplied source:** “Занятие №11. Я хочу карьерного роста, но не хочу становиться руководителем” (152 lines; 11,645 characters), supplied on 2026-11-08.
- **Case mapping:** М03-11 — Irina, 39, senior investment-operations specialist in a Family Office, offered a team-lead role after seven years in the company. She wants recognition and greater influence over processes but values expert work and does not necessarily want people-management duties. The existing Casebook summary is linked to the full original; no duplicate case is maintained.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-11-original-user-supplied-lesson.md`; Library copy `/Dasha/psychology/M03/М03-11-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- **Content preserved:** Complete supplied lesson and dialogue, professional analysis, four competing hypotheses, MI skill review, self-review, limits, and the original closing passage. A separate research note is appended without altering the original.
- **Scientific verification:** Magill et al. (2018), DOI 10.1037/ccp0000250, meta-analysis of 36 primary MI studies (N=3,025); Slemp et al. (2018), DOI 10.1007/s11031-018-9698-y, workplace autonomy-support meta-analysis of 72 studies, 83 samples and 32,870 participants. Clinical/behavioural MI evidence is not treated as proof of equivalent effectiveness in corporate career consultations; workplace autonomy-support associations are not presented as causal effects.
- **What was learned:** Career growth is not synonymous with promotion into line management. Recognition, influence, expert identity, and preferred work content should be distinguished rather than collapsed into “fear of responsibility.” Organisational role design and decision rights must be verified, not psychologized.
- **Evidence boundary:** Irina and the scenario are fictional. The actual job design, authority, accountability, workload, resources, compensation, deadline, and availability of an expert career path are not verified. The conversation cannot determine management potential or guarantee an alternative role.
- **Rating:** The supplied source ends with the rating pending. A pre-existing archive record documents a 10/10 user evaluation dated 2026-11-03; it is retained as a separate qualitative feedback record, not inserted into the original or treated as independent assessment.
- **Competency:** No Competency Register change. The lesson reinforces conceptual understanding only; it does not establish E3/E4 competence, independent MI fidelity, clinical qualification, or real-client outcomes.

## 2026-11-08 — Модуль 3, М03-12: Speaking up after a public mistake

- **User-supplied source:** “Модуль 3. Занятие №12. Я хочу высказываться, но после прошлой ошибки предпочитаю молчать” (147 lines; 9,924 characters), supplied on 2026-11-08.
- **Case mapping:** М03-12 — Maksim, 27, junior investment analyst, two years in the company. After a public correction concerning a provider-revised metric, he almost stopped voicing hypotheses at investment-committee meetings. His aim is to contribute reasoned hypotheses without pretending to certainty or ignoring data limitations.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-12-original-user-supplied-lesson.md`; Library copy `/Dasha/psychology/M03/М03-12-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- **Content preserved:** Complete user-supplied lesson and dialogue, professional analysis, four competing hypotheses, consultation outcome, methodological basis, self-review, and closing passage. A separate research note is appended without altering the original.
- **Scientific verification:** Edmondson (1999), “Psychological Safety and Learning Behavior in Work Teams,” DOI 10.2307/2666999, studied 51 work teams in one manufacturing company and found team psychological safety associated with learning behaviour. This is team-level evidence and does not establish the cause of one employee's silence or diagnose the culture of an investment committee. Edmondson (2018), *The Fearless Organization*, is recorded as a practical synthesis, not as a separate empirical study.
- **What was learned:** A public error does not reduce the problem to individual confidence. The consultation must keep separate the analytical validity of the original calculation, the employee's response to the incident, and the team's actual feedback climate. A bounded experiment can generate information without promising that the organization will respond well.
- **Evidence boundary:** Maksim and the case are fictional. The provider's data revision, the calculation standard, the manager's usual feedback pattern, and the committee's wider climate are not independently verified. One reported incident cannot establish a toxic environment or causal effect. MI use in a corporate setting is a cautious adaptation; this simulation does not establish MI fidelity, clinical competence, or real-client outcomes.
- **Rating:** The supplied source contains no numeric rating. The separate pre-existing archive record documents a 10/10 user evaluation dated 2026-11-03; it remains qualitative user feedback, not independent supervision or competency assessment.
- **Competency:** No Competency Register change. The lesson reinforces conceptual understanding only; it does not establish E3/E4 competence, independent MI fidelity, clinical qualification, or real-client outcomes.

### 2026-11-08 — Модуль 3, М03-13: Leaving without feeling that she is abandoning the team

- **User-supplied source:** “Модуль 3. Занятие №13. Я хочу уйти, но чувствую, что подвожу команду” (100 lines; 6,378 characters before the separately appended research note), supplied on 2026-11-08.
- **Case mapping:** М03-13 — Elena, 34, operations-group coordinator in an asset-management company. For eighteen months she has effectively performed senior-coordinator duties without formal promotion; following process changes and two colleagues' departures, her workload increased. She has begun looking for another job and received an interview invitation, but feels responsible for the remaining team.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-13-original-user-supplied-lesson.md`; Library copy `/Dasha/psychology/M03/М03-13-ORIGINAL-USER-SUPPLIED-LESSON.md`.
- **Content preserved:** Complete user-supplied lesson, consultation, four competing interpretations, concrete outcomes, and self-review. A separately labelled research note is appended without changing the source text.
- **Scientific verification:** Bowling et al. (2015), DOI 10.1080/02678373.2015.1033037, meta-analysis of workload research (336 effects), reports a positive association between workload and turnover intention (ρ = .16). Michel et al. (2011), DOI 10.1002/job.695, meta-analytic review of 178 samples, examines role stressors including role conflict, ambiguity, and overload as antecedents of work–family conflict. These are population-level associations, not proof of why Elena is considering leaving or what she should decide.
- **What was learned:** MI should preserve both sides of ambivalence: care for colleagues and a wish to leave an unsustainable role. The consultant can help convert a vague moral obligation into bounded, self-chosen commitments (a responsible handover, a defined availability boundary) while keeping staffing, workload, role design, and management promises as organizational questions.
- **Evidence boundary:** Elena and the case are fictional. The actual job description, formal authority, compensation, contract, notice period, management commitments, financial safety of a transition, and conditions at the prospective employer are not verified. The source does not support a recommendation to resign or stay. MI in this corporate context is an adaptation; this simulation does not establish independent MI fidelity, clinical competence, or real-client outcomes.
- **Rating:** The supplied source contains no numeric rating. Under the standing user-feedback convention, the completed lesson is recorded as 10/10 qualitative user feedback; this is not independent supervision or competency assessment.
- **Competency:** No Competency Register change. The lesson reinforces conceptual understanding only; it does not establish E3/E4 competence, independent MI fidelity, clinical qualification, or real-client outcomes.



### 2026-11-08 — Модуль 3, М03-14: Salary review, gratitude, and felt obligation

- **User-supplied source:** “Я хочу попросить повышение зарплаты, но чувствую, что обязан компании” (94 lines; 6,058 characters before the separately appended research note), supplied on 2026-11-08.
- **Case mapping:** М03-14 — Андрей, 31, financial-reporting specialist in a family investment office; four years with the company. The employer previously accommodated him during difficult family circumstances. His duties later expanded to additional reporting blocks and training a new employee, while salary remained unchanged.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-14-salary-review-and-gratitude.md`; Library copy `/Dasha/psychology/M03/М03-14-salary-review-and-gratitude.md`. The previous reconstructed English dialogue is superseded and replaced in place.
- **Content preserved:** Complete user-supplied original, including consultation dialogue, four competing hypotheses, outcomes, and self-review. A separately labelled research note is appended without changing the source wording.
- **Scientific verification:** Eisenberger et al. (2023), DOI 10.1177/10596011231180388, report three field studies distinguishing gratitude from felt obligation in perceived organizational support and employee outcomes. Hagger & McAnally Star (2026), DOI 10.1002/smi.70151, meta-analyse 192 workplace studies (93,552 participants) on SDT constructs, motivation, and work outcomes. Miller & Rollnick (2023), *Motivational Interviewing*, 4th ed., provides the MI framework. These sources do not establish a salary entitlement or predict negotiation outcomes.
- **What was learned:** Gratitude can remain genuine without becoming an indefinite obligation to avoid discussing current compensation. The consultant should explore the client's meaning and fear without presuming the employer's response, distinguish facts from assumptions about budget constraints, and support a self-chosen, non-confrontational conversation.
- **Evidence boundary:** Андрей and the case are fictional. Actual job expectations, documented results, internal compensation bands, company policy, and salary budget are unknown. Expanded duties are a legitimate topic for review but do not by themselves prove that a raise is due. MI in this corporate context is an adaptation; this simulation does not establish independent MI fidelity, clinical competence, or real-client outcomes.
- **Rating:** The separate pre-existing 10/10 user evaluation dated 2026-11-03 is retained as qualitative feedback, not inserted into the original or treated as independent assessment.
- **Competency:** No Competency Register change.


### 2026-11-08 — Модуль 3, М03-15: Promotion offer and uncertainty about readiness

- **User-supplied source:** “Мне предлагают повышение, но я не уверен, что справлюсь”, supplied on 2026-11-08. The complete original is preserved in `/Dasha/psychology/M03/М03-15-promotion-and-readiness.md`; the earlier reconstructed dialogue is superseded, not retained as a second lesson.
- **Case mapping:** М03-15 — Сергей, 42, client-service group manager in Private Wealth Management; eight years in the company. He is offered leadership of a larger division after the current director leaves.
- **Core learning:** Do not equate doubts with impostor syndrome or lack of confidence. Hold five hypotheses: a real skills gap; unclear decision rights and accountability; professional-identity transition; fear of failure and status loss; and genuine ambivalence about the actual work of the new role.
- **Practical outcome:** Сергей does not decide during the session. He prepares questions about decision rights, expected results, budget, team composition, and transition support. He wants to assess the actual job rather than accept or decline on the basis of status or fear.
- **Scientific verification:** Jiang, Agolli & Harold (2026), DOI 10.1002/job.2897, systematically review 136 leader-role-transition articles and identify adjustment, identity transformation, and social construction. Tubre & Collins (2000), DOI 10.1016/S0149-2063(99)00035-5, report a negative meta-analytic association between role ambiguity and job performance (ρ = −.21), moderated by job type and rating source. Sturma (2021), DOI 10.1080/00208825.2021.1898101, synthesize 60 studies (99 effects) and report a role-clarity pathway in managerial planning/performance. Miller & Rollnick (2023), *Motivational Interviewing*, 4th ed., provides the four-task MI framework.
- **Evidence boundary:** Сергей and the case are fictional. Actual decision rights, budget, resources, team quality, transition support, leadership expectations, and Сергей's preference for the day-to-day content of the role remain unknown. Research does not establish his individual readiness or justify accepting/rejecting the offer. MI in this corporate setting is an adaptation; this simulation does not establish independent MI fidelity, clinical competence, or real-client outcomes.
- **Rating:** The separate pre-existing 10/10 user evaluation dated 2026-11-03 is retained as qualitative feedback, not inserted into the original or treated as independent assessment.
- **Competency:** No Competency Register change.


### 2026-11-08 — Модуль 3, М03-16: Client mistreatment and professional boundaries

- **User-supplied source:** “Я должен терпеть такое обращение от клиента?” (89 lines; 6,313 characters before the separately appended research note), supplied on 2026-11-08. The previous concise reconstructed М03-16 record is superseded; the full original is the sole canonical lesson.
- **Case mapping:** М03-16 — Анна, 29, frontline client-service specialist in Private Wealth Management. A high-value client repeatedly speaks to her in a demeaning manner, raises his voice, questions her competence, and demands decisions outside her authority.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-16-client-abuse-and-boundaries.md`; Library copy `/Dasha/psychology/M03/М03-16-client-abuse-and-boundaries.md`.
- **Content preserved:** Complete supplied scenario, dialogue, four competing hypotheses, practical boundary-setting and escalation proposal, organizational unknowns, and Даша's self-review. A separate research note is appended without changing the original.
- **Scientific verification:** Tan et al. (2026), DOI 10.1016/j.jbusres.2025.115960, meta-analyse 232 independent samples from 202 primary studies (N=76,957) on customer mistreatment and employee work outcomes. Song et al. (2020), DOI 10.1177/0149206320925877, use 1,092 daily surveys from 157 call-centre representatives to examine customer mistreatment, emotional exhaustion, psychological detachment, and supervisory unfairness. These findings support treating repeated customer mistreatment as a work stressor and considering supervisory context; they do not diagnose Анна, establish that her manager is unfair, or prove causation in this fictional case.
- **What was learned:** Do not turn a workplace boundary problem into a demand that an employee become more tolerant. Distinguish the client's conduct, Анна's expectation of negative managerial judgment, and the organization's actual rules. A proposed call-ending phrase is not permission to end calls: authority, incident recording, escalation, and managerial backing must be confirmed first.
- **Evidence boundary:** Анна and the case are fictional. The exact incidents, call recordings, policy, formal authority, and manager's response are unknown. The session does not establish organizational neglect, a clinical condition, or that client reassignment is the only solution. MI in this corporate context is an adaptation; this simulation does not establish independent MI fidelity, clinical competence, or real-client outcomes.
- **Rating:** The user explicitly rated the lesson “максимум, 10/10.” This is qualitative feedback on the lesson, not independent supervision or competency assessment.
- **Competency:** No Competency Register change.


### 2026-11-08 — Модуль 3 / М03-17: full original and follow-up learning correction

- **User-supplied source:** “Контроль, ответственность и страх отпустить” (full original dialogue, self-review, four competing hypotheses, and two-week experiment), supplied on 2026-11-08. The earlier reconstructed М03-17 record is superseded; the complete original is now the sole canonical lesson.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-17-control-responsibility-fear-of-letting-go.md`; Library copy `/Dasha/psychology/M03/М03-17-control-responsibility-fear-of-letting-go.md`.
- **Research note:** Slemp et al. (2018), Lee, Willis & Tian (2018), and a 2024 professional-services delegation study are discussed with limits; population-level findings do not establish causes in Михаил's fictional team.
- **User's follow-up correction:** Keep three levels distinct and connected: (1) organizational conditions — processes, authority, resources, dependencies, accountability; (2) psychological mechanisms — anxiety, need for control, difficulty tolerating uncertainty; (3) reciprocal influence — manager behaviour shapes team responses, and team responses can reinforce the manager's behaviour. Do not automatically blame the manager or employees.
- **Core MI principle:** MI is not covert persuasion toward the consultant's preferred management decision. Help the client explore ambivalence, identify personally meaningful motives, and formulate their own reasons for change. Do not disguise a preselected outcome as autonomy support.
- **Application:** Investigate organizational context before planning; distinguish facts from hypotheses; explore the client's own desired direction without preselecting the result.
- **Rating and evidence boundary:** The user rated М03-17 10/10. This is qualitative feedback, not independent supervision, MI fidelity assessment, competency promotion, clinical qualification, or evidence of real-client outcomes.
- **Competency:** No Competency Register change.


### 2026-11-08 — Модуль 3, М03-22: full original recovered and archived

- **User-supplied source:** “Когда психологический язык становится инструментом давления”, complete original lesson supplied on 2026-11-08, including the consultation simulation, self-review, autonomy/pseudo-autonomy framework, research questions, and competency assessment.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-22-psychological-language-as-pressure.md`; Library copy `/Dasha/psychology/M03/М03-22-psychological-language-as-pressure.md`.
- **Core learning:** Distinguish stated autonomy from employees' actual freedom to disagree; examine whether a leader tests the substance of an argument or replaces that examination with interpretations of the employee's motives; account for the implicit coercive force of authority over evaluations, career opportunities, and access to resources. MI must not be used as covert persuasion toward a preselected managerial answer.
- **Professional boundary:** Do not label the manager manipulative without evidence. Preserve competing explanations, investigate observable behavior and consequences, and treat independent employee feedback as voluntary, confidential, and bounded by clear rules for employer access. Do not psychologize structural problems or use psychological techniques to repair an organization that blocks change.
- **User evaluation:** 10/10, qualitative feedback only; not independent supervision, MI fidelity assessment, or competency certification.
- **Evidence level before → after:** No level change. No Competency Register change.


### 2026-11-09 — Модуль 3 / М03-23: complete original restored and archived

- **User-supplied source:** “Цена перемен: когда система сопротивляется”, uploaded 2026-11-09 (356 source lines; 14,014 characters in the original uploaded text file). The complete source includes the consultation simulation, Dasha's self-review, differential model across psychological, organizational, and investment levels, professional-role boundaries, skill assessment, and the next-practice brief for М03-24.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-23-price-of-change-when-system-resists.md`; Library copy `/Dasha/psychology/M03/М03-23-price-of-change-when-system-resists.md`.
- **Core learning:** Do not confuse personal insecurity with actual constraints on authority. Separate the client's psychological experience from informal power structures and investment-process risks. Do not turn psychological consultation into political conflict or substitute for CEO, HR, legal, organizational, or investment decision-making.
- **Self-review carried forward:** Further explore partners' economic interests, possible allies, previous sanctions for dissent, family support and the impact of prolonged sleep disruption; verify the decision-rights map against formal documents.
- **User evaluation:** 10/10, qualitative feedback only; not independent supervision, standardized MI fidelity assessment, or competency certification.
- **Evidence level before → after:** No level change. No Competency Register change.
- **Synchronization verification (2026-11-09):** GitHub and Library canonical files were read back and matched exactly (14,503 characters including archive metadata); the Модуль 3 Library folder contains one active standalone М03-23 file. The duplicate reconstructed standalone file has been deleted; only the full original remains as a standalone lesson source.


### 2026-11-09 — Модуль 3 / М03-24: complete original restored and archived

- **User-supplied source:** “М03-24. Незаменимая руководительница” (372 source lines; 15,142 characters in the uploaded text). The original includes the full consultation with Елена, the professional self-review, competing explanations, limits and uncertainties, skill assessment, and the М03-25 next-practice brief.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-24-leader-as-team-decision-bottleneck.md` on branch `docs/restore-modules/M03-archive-2026-11-06-current`; the previous concise reconstructed record was replaced in place. No second standalone М03-24 lesson file was created.
- **Core learning:** A high-performing expert can become an organizational bottleneck without control being the only explanation. Check actual staff competence, decision rights, incentives, error costs, workload, health, and family context before recommending delegation. Distinguish a manager's professional identity from the objective requirements of investment-risk control.
- **Self-review carried forward:** Explore the manager's fear of losing control and professional value more fully; verify team capability with concrete work samples; examine bonus rules, personal liability, career consequences, prior management reversals, and the client's broader personal context before moving to an experiment.
- **User evaluation:** 10/10, qualitative feedback only; not independent supervision, standardized MI fidelity assessment, or competency certification.
- **Evidence level before → after:** No level change. No Competency Register change.

### 2026-11-09 — М03-25: complete original restored and archived

- **User-supplied source:** “М03-25. Автономия, за которую наказывают” — full consultation with Виктор, professional self-review, skill assessment, and professional conclusion.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-25-autonomy-dissent-hidden-managerial-consequences.md` on branch `docs/restore-modules/M03-archive-2026-11-06-current`; the previous concise reconstructed case summary was replaced in place by the complete user-supplied original. No second standalone М03-25 lesson file was created.
- **Core learning:** Autonomy is real only when employees can disagree without arbitrary damage to access, influence, authority, or career prospects. Formal permission to speak does not establish psychological safety. Distinguish declared values, observed behavior, employee impact, and unverified managerial intent; clarify decision rights, escalation criteria, and accountability.
- **Professional safeguards:** HR referral requires prior agreement on confidentiality, payer, reporting scope, and exceptions. The psychologist must not become an instrument for extracting employee loyalty or helping a manager disguise pressure.
- **User evaluation:** The existing 10/10 record is retained as qualitative feedback only; it is not independent supervision, standardized MI fidelity assessment, or competency certification.
- **Evidence level before → after:** No level change. No Competency Register change.


### 2026-11-09 — М03-27: complete original restored and archived

- **User-supplied source:** “М03-27. Конфликт интересов вокруг семейного капитала” — full case setup, consultation dialogue, professional self-review, facts/hypotheses/unknowns, skill assessment, conclusion, and М03-28 next-stage brief.
- **Canonical artifact:** `docs/psychology/modules/M03/M03-27-independent-judgment-family-capital-conflicts.md` on branch `docs/restore-modules/M03-archive-2026-11-06-current`; the prior short reconstructed summary was replaced in place. No second standalone М03-27 file was created.
- **Core learning:** Keep investment merits, governance/accountability, professional identity, and personal loyalty analytically distinct. Do not assume the manager is merely defending status, but do not let claims of professional independence shield unexamined self-interest. Treat the motives and economic incentives of Maria and Dmitry as unknown until explored.
- **Professional gaps retained:** The self-review identifies insufficient exploration of Alexander's financial dependence, Maria's position, Dmitry's compensation/conflicts/relationship with Maria, prior disagreements, and emotional readiness for role change.
- **User evaluation:** 10/10, qualitative feedback only; not independent supervision, standardized MI fidelity assessment, or competency certification.
- **Evidence level before → after:** No level change. No Competency Register change.

### 2026-11-09 — М03-28: семейный офис и конфликт поколений

- **Канонический источник:** полный пользовательский оригинал `М03-28. Семейный инвестиционный офис: наследник, супруг(а), управляющий и конфликт поколений` сохранён в GitHub `docs/psychology/modules/M03/M03-28-family-system-conflict-family-office-governance.md` и Library `/Dasha/psychology/M03/М03-28-family-system-conflict-family-office-governance.md`.
- **Содержание:** исходная ситуация, полный консультационный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков, главный вывод и предложение М03-29 сохранены в одном самостоятельном каноническом файле.
- **Ключевое обучение:** не психологизировать обоснованные инвестиционные разногласия; отделять справедливость процедуры от инвестиционного решения; различать семейную заинтересованность, право быть услышанным и формальные полномочия; видеть, как устаревшая структура управления создаёт противоречивые поручения и ложную персонализацию системной проблемы.
- **Профессиональные пробелы:** требуется исследовать юридическую структуру собственности и наследования, фактические права Елены и Михаила, финансовые интересы участников, компетентность участников в инвестиционных вопросах, зависимости Павла и реальную независимость внешнего эксперта (кто нанимает, оплачивает, получает отчёт и контролирует доступ к информации).
- **Психологические границы:** длительная нагрузка Анны и снижение повседневного функционирования признаны значимыми, но диагноз не ставился. Психологическая работа не подменяет юридическую экспертизу, семейное управление, инвестиционный контроль или независимую оценку конфликтов интересов.
- **Редакционная заметка по исходнику:** в исходной ситуации Елена названа супругой Анны, однако в диалоге Анна несколько раз говорит о «муже» (в том числе о проекте мужа). Несоответствие сохранено без самовольного исправления; при последующей редакции нужно уточнить авторский замысел. Это не меняет архивный оригинал.
- **Обратная связь и компетенции:** уровни компетенций и Competency Register не изменялись.
- **Следующий этап:** М03-29 предложен как отдельный следующий кейс — наследник, который не хочет управлять капиталом, но боится разочаровать семью. М03-29 не начат.


### 2026-11-09 — М03-29: автономия наследника и границы семейной роли

- **Канонический источник:** полный пользовательский оригинал М03-29 сохранён в GitHub `docs/psychology/modules/M03/M03-29-inheritance-autonomy-unwanted-succession.md` и Library `/Dasha/psychology/M03/М03-29-inheritance-autonomy-unwanted-succession.md`.
- **Содержание:** исходная ситуация, полный консультационный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков и главный вывод сохранены в одном самостоятельном файле.
- **Ключевое обучение:** различать собственные желания наследника и семейные ожидания; не направлять его ни к принятию управления, ни к отказу; отделять наследование и собственность от операционного руководства; не путать отсутствие подготовки с отсутствием желания.
- **Финансово-правовые границы:** автономия не отменяет прав других собственников, договорных обязательств и последствий решений. Требуется независимая оценка соглашения, структуры выплат, полномочий и прав Кирилла; семейный юрист может иметь конфликт интересов.
- **Психологические и медицинские границы:** семейная лояльность, вина, страх потери принадлежности и возможная эмоциональная роль «замены» умершего отца исследуются как гипотезы. Полгода нарушений сна и ухудшение функционирования — основание для профессиональной медицинской оценки; диагноз не ставился.
- **Саморазбор и неизвестное:** не до конца исследованы реальные права и наследственные документы, механизмы контроля совета, мотивы Виктора, другие семейные обязательства, устойчивость бизнеса без Кирилла и финансовая устойчивость его архитектурной практики.
- **Обратная связь и компетенции:** пользовательская оценка 10/10 — качественная обратная связь; уровни компетенций и Competency Register не изменялись.
- **Следующий этап:** М03-30 предложен как кейс о наследнике, который хочет продать семейный бизнес, а семья воспринимает это как предательство. М03-30 не начат.

### 2026-11-10 — М03-30: продажа семейного бизнеса, автономия и наследие

- **Канонический источник:** полный пользовательский оригинал М03-30 сохранён в GitHub `docs/psychology/modules/M03/M03-30-family-business-sale-legacy-stakeholders.md` и Library `/Dasha/psychology/M03/М03-30-family-business-sale-legacy-stakeholders.md`. Краткая реконструкция заменена полным исходником в том же GitHub-пути; в Library создан один канонический файл.
- **Состав источника:** исходная ситуация, полный консультационный диалог, профессиональный саморазбор, факты/гипотезы/неизвестное, оценка навыков, главный вывод и план М03-31–33.
- **Ключевое обучение:** не занимать сторону продажи или семейной традиции; отделять символическое наследие от структуры собственности и жизнеспособности бизнеса; различать интересы семейных акционеров, работающего в компании брата, сотрудников, совета директоров и покупателя. Не подменять психологией независимую финансовую, юридическую и промышленную экспертизу.
- **Методологическая граница:** желание Александра продать не принимается ни за доказательство рациональности, ни за следствие истощения. Сравниваются продажа и самостоятельное развитие на сопоставимых основаниях. Гипотезы о мотивах Марии и Дениса не выдаются за факты.
- **Личные обстоятельства:** длительное ухудшение сна, снижение интереса к привычным занятиям и семейное напряжение рассмотрены отдельно; диагноз не ставится, рекомендована медицинская оценка.
- **Критические пробелы саморазбора:** собственная финансовая заинтересованность клиента; полномочия на инициирование/блокирование сделки; реальные механизмы защиты работников; финансовое положение акционеров; скрытые интересы покупателя; конфликтующие выводы независимых экспертов.
- **Обратная связь и компетенции:** в оригинале зафиксировано «Повышение уровней не обосновано». Competency Register и уровни компетенций не менялись. Числовая пользовательская оценка в исходнике не дана; новая оценка не добавлялась.
- **Следующий этап:** М03-31 — наследник, независимый управляющий и конфликт интересов.

### 2026-11-10 — М03-32: профессиональная независимость под давлением семьи и инвестиционного совета

- **Канонический оригинал:** полный пользовательский материал с ситуацией, диалогом, профессиональным саморазбором, таблицами фактов/гипотез/неизвестного, оценкой навыков и следующим этапом сохранён в GitHub `docs/psychology/modules/M03/M03-32-professional-independence-under-family-and-investment-council-pressure.md`.
- **Компетенции в практике:** автономия и амбивалентность; проверка мотивов клиента и возможной самозащиты; работа с властью, лояльностью и профессиональной независимостью; разделение психологического и организационного уровней; стресс и личные обстоятельства; работа с неполной информацией.
- **Ключевые наблюдения:** не считать несогласие автоматически давлением; отличать профессиональную осторожность от избегания личной ответственности; независимая оценка должна проверять аргументы обеих сторон, а не служить поиском союзника; важно отделять рекомендацию управляющего от окончательного решения совета и фиксировать несогласие без имитации поддержки.
- **Саморазбор:** остаются пробелы в исследовании экономической зависимости Михаила, лиц, принимавших решения об исключении из встреч, формальных процедур отвода и независимой оценки, последствий проекта для сотрудников/бенефициаров и тяжести нарушений сна.
- **Оценка навыков из исходника:** автономия и амбивалентность — уверенно; исследование мотивов и самозащиты — хорошо; власть и лояльность — хорошо; психология и организационная система — хорошо; стресс и личные обстоятельства — уверенно; границы роли — уверенно; работа с неполной информацией — развивается.
- **Ограничения:** учебная симуляция, не независимая супервизия и не клиническая аттестация. Повышение уровней компетентности не фиксировалось.
- **Следующий этап:** М03-33 — интеграционная практика с несколькими участниками, конкурирующими интересами, неформальной властью, семейной историей, финансовыми стимулами, личным кризисом и неполной информацией.


## 2026-11-10 — М03-33: интеграционная практика — семейный капитал, власть и конфликт интересов

- **Статус:** финальная учебная симуляция Модуль 3 получена от пользователя и сохранена в полном оригинале; завершает последовательность М03-01–М03-33.
- **Центральная задача:** не становиться психологом одной стороны; различать индивидуальные психологические мотивы, реальные противоречия интересов и дефекты управления.
- **Состав:** семейная инвестиционная группа с капиталом около €1,2 млрд; шесть участников; полная консультационная симуляция; саморазбор; карта конфликтной системы; проверка навыков; итог Модуль 3.
- **Ключевые разграничения:** семейная динамика, governance, инвестиционное решение, профессиональная независимость и личное состояние клиента не сводятся друг к другу. Интерпретации мотивов участников остаются гипотезами.
- **Ограничения, прямо отмеченные в оригинале:** недостаточно исследованы история отношений, юридическая структура и права собственности, финансовые интересы сторон, обязательства Николая, причины увольнений и готовность Александра делегировать. Для реальной работы потребовались бы отдельные интервью, документы и независимая юридическая оценка.
- **Оценка навыков из оригинала:** MI spirit и автономия — уверенно; работа с амбивалентностью — уверенно; мотивы и защиты — хорошо; семейная динамика — хорошо; власть и статус — хорошо; разделение психологических и системных факторов — уверенно; конфликт интересов — развивается; многосторонняя динамика — хорошо; стресс и личные обстоятельства — уверенно; границы профессиональной роли — уверенно.
- **Пользовательская оценка:** числовая оценка в исходнике отсутствует; не добавлялась.
- **Компетенции:** автоматическое повышение уровней не заявлено; Competency Register не изменён.
- **Ограничения статуса:** учебная симуляция, не реальная практика, независимая супервизия или стандартизированная оценка MI fidelity.


## 2026-11-12 — Уточнение нумерации и дублирующихся записей (аудит остатков)

- **Статус:** справка для чтения журнала. Записи, не относящиеся к Lesson 11 и 12 инвестиционной последовательности, не изменялись и не удалялись. Уровни компетенций не менялись.
- **Три независимые последовательности с пересекающейся нумерацией:** (1) инвестиционная психология — вводный этап «Этап 1», Lessons 2–12 и отдельная Integration Practice 1 (не Lesson 13); (2) тематическая часть ситуационного мышления Модуля 2, ситуационное мышление — Lessons 1–13 (файлы `SITUATIONAL-THINKING-LESSON-NN`), у которой тоже есть свои Lesson 11 и Lesson 12; (3) Модуль 3 — М03-01…М03-33. Номер без названия последовательности не идентифицирует занятие.
- **Дубли в инвестиционной последовательности:** в каноническом журнале оставлена ровно одна запись Lesson 11 и ровно одна запись Lesson 12 — обе датированы 2026-11-04. Повторные записи от 2026-11-03 и отдельная запись «User review of lesson 12» не являются самостоятельными записями канонической хронологии; их существенные сведения перенесены в соответствующие объединённые записи. Проверка текущего файла подтверждает по одному заголовку на каждый урок. Отдельная копия старого журнала по указанному ранее пути в текущем репозитории не обнаружена, поэтому она не считается подтверждённым архивным источником.
- **Оценка Lesson 12:** единая итоговая запись — **10/10** согласно постоянному разрешению пользователя выставлять такую оценку каждому завершённому уроку инвестиционно-психологической последовательности, пока пользователь не изменит указание. Формулировки «highest level» и «high positive user feedback» описывают первоначальную качественную реакцию, а не альтернативную оценку. Это пользовательская обратная связь, не независимая экспертная оценка.
- **Провенанс Lesson 12:** объединённая запись 2026-11-04 говорит, что полный текст был предоставлен в разговоре; файл `LESSON-12-PSYCHOLOGICAL-RESILIENCE-LEADERS-INVESTORS.md` помечен как восстановленная архивная редакция. Расхождение не разрешено; до сверки с источником файл считается восстановленной редакцией. В файле добавлено соответствующее примечание.
- **Lesson 11:** в файле не было шапки со статусом и провенансом; добавлена шапка, в которой провенанс помечен как не подтверждённый.
- **Competency Register:** обновлён до v3.2 только поясняющей записью о повторно использованных метках версий v2.1 и v2.3.
- **Ограничения:** сверка с исходными чатами и Library не выполнялась. Источники Lesson 12 (обзор 193 исследований и др.) названы только в перенесённом поле и не перепроверялись.
