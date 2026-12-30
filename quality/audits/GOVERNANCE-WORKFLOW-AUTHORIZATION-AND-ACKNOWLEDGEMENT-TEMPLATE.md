# Governance / Workflow — Action Authorization and Recipient Acknowledgement Record

**Document type:** reusable operational record template  
**Status:** TEMPLATE — operational aid; does not amend Governance or grant standing authority.  
**Applies to:** one atomic external action or one explicit handoff. Create a separate record for each materially distinct action.

## A. Request and action identity

| Field | Value |
|---|---|
| Record ID | `[unique ID]` |
| Date / time / timezone | `[timestamp]` |
| Request / task | `[purpose]` |
| Requester / authorizer | `[identity or role]` |
| Executor | `[person / agent / service]` |
| Intended recipient (if a handoff exists) | `[identity / role, or N/A]` |
| Target system / repository / environment | `[exact target]` |
| Object and operation | `[atomic action, exact resource/path]` |

## B. Authority check — complete immediately before the action

| Required check | Evidence |
|---|---|
| Applicable canonical rule | `[document, section, repository, ref/commit]` |
| Exact authorization source | `[direct instruction or standing authorization; quote or precise reference]` |
| Scope covered | `[operation, target, environment, extent]` |
| Explicit exclusions / prohibitions | `[list; do not leave implicit]` |
| Expected side effects | `[CI, notifications, integrations, publication, data effects, etc.]` |
| Reversibility / recovery | `[assessment and recovery path]` |
| Decision | `ALLOW` / `STOP` |
| Decision rationale | `[why the authority matches this exact action]` |

**Gate:** If the rule, authorization, target, scope, or side effects are unclear, record `STOP` and do not execute. Permission for one operation does not authorize adjacent operations.

## C. Executor acknowledgement

The executor confirms before acting:

- [ ] I have read the applicable rule and identified the exact target.
- [ ] I understand the authorized scope and exclusions.
- [ ] I will stop if the actual target or side effects differ.
- [ ] I will verify the result and report failures honestly.

**Executor acknowledgement:** `[identity, date/time, concise confirmation]`

## D. Recipient acknowledgement — only for an actual handoff

| Field | Value |
|---|---|
| Handoff item / expected deliverable | `[exact item and expected outcome]` |
| Recipient | `[identity / role]` |
| Delivery reference | `[link, commit, message, or record]` |
| Recipient acknowledgement | `RECEIVED` / `REJECTED` / `PENDING` / `N/A — no separate recipient` |
| Acknowledged scope / limitations | `[recipient's confirmation, or N/A]` |
| Date / time / evidence | `[timestamp and exact acknowledgement reference]` |

A recipient acknowledgement confirms receipt and understanding only. It is **not** authorization, approval, acceptance of quality, or permission for further action. Do not fill this section from an executor's assumption or from delivery alone.

## E. Execution and verification

| Field | Value |
|---|---|
| Actual action performed | `[what actually happened]` |
| Result | `SUCCESS` / `PARTIAL` / `FAILED` / `NOT EXECUTED` |
| Actual side effects | `[observed effects; distinguish expected from unexpected]` |
| Verification method | `[readback, test, status, checksum, etc.]` |
| Verification result | `[evidence and exact refs]` |
| Deviations / incidents | `[or none observed]` |
| Follow-up owner / action | `[or none]` |
| Closure status | `OPEN` / `CLOSED` / `BLOCKED` |

## F. Record integrity

- Preserve the original authorization wording and source reference; do not rewrite it as a stronger approval.
- Record actual timestamps and identifiers where available. Use `NOT RECORDED` or `NOT AVAILABLE` rather than guessing.
- Never backfill historical authorization or acknowledgement as if it were contemporaneous.
- Keep secrets, access tokens, credentials, and unnecessary personal data out of the record.
- Store the record in the owning project's canonical repository and link to the exact branch/ref. A saved record does not itself confer authority.
