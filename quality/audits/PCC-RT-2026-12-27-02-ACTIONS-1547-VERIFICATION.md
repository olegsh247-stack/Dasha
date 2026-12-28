# PCC-RT-2026-12-27-02 — GitHub Actions run 1547 verification

**Record type:** CI verification note  
**Date checked:** 2026-12-28  
**Repository:** `olegsh247-stack/Dasha`  
**Branch:** `work/pcc-retrieval-trace-2026-12-27`  
**Commit checked:** `8fd8ee9f682de3f4c1b70a8cade809266369dd13`  
**Workflow run:** [Repository quality #1547](https://github.com/olegsh247-stack/Dasha/actions/runs/52262141462)  
**Run ID:** `52262141462`  
**Overall conclusion:** `FAILURE` — only the Markdown link-check job failed.

## 1. Scope and method

Read-only inspection of the workflow run attached to the exact branch commit above. Retrieved the workflow-run metadata, job summaries, and complete logs for the failed job. No workflow was rerun, no source links were edited, and no repository settings or Actions configuration were changed.

The current workflow file `.github/workflows/quality.yml` was read from the checked branch. It runs on `push`, `pull_request`, and `workflow_dispatch`. The link checker accepts HTTP status ranges `100..=103,200..=299,403`; other statuses fail the job.

## 2. Job results

| Job | Result |
|---|---|
| Markdown lint (baselines excluded) | SUCCESS |
| Validate manifest and curriculum invariants | SUCCESS |
| Check Markdown links (HTTP 403 inconclusive) | FAILURE |

The failed job checked 416 link occurrences / 281 unique URLs: 414 successful, 2 errors, 0 timeouts, 28 redirects.

## 3. Exact failure evidence

Both errors were HTTP `503 Service Unavailable`, not HTTP 403:

1. `psychology/modules/M03/M03-06-return-to-previous-behaviour.md`, line 179, column 272  
   `https://doi.org/10.1038/s41562-025-02312-4`  
   DOI resolver redirected to `https://www.nature.com/articles/s41562-025-02312-4`, which returned 503.

2. `psychology/modules/M03/M03-17-control-responsibility-fear-of-letting-go.md`, line 181, column 183  
   `https://doi.org/10.1007/s11031-018-9698-y`  
   DOI resolver redirected to `http://link.springer.com/10.1007/s11031-018-9698-y`, which returned 503.

Lychee exited with code 2. The run log reports no other link-check errors.

## 4. Interpretation and limits

- The failure is isolated to two external DOI/publisher responses returning 503 during this run.
- The other two jobs succeeded, so this run does not show a Markdown lint failure or a manifest/curriculum invariant failure.
- The workflow job label mentions HTTP 403, but the actual failing responses were 503. The configured accepted range includes 403 and does not include 503.
- A 503 is a server-side availability response observed by the runner at that time. This run alone does not establish that either DOI is permanently broken, that the cited publication is unavailable, or that the Markdown reference is incorrect.
- No independent current availability check of the two publisher endpoints was performed.

## 5. Actions taken / not taken

**Taken:** inspected run metadata, all job summaries, the failed job log, and the current workflow configuration on the checked branch.

**Not taken:** no rerun, no edit to Markdown references, no change to `.github/workflows/quality.yml`, no change to repository settings, no change to `main`, no PR, no merge, no branch operation.

## 6. Recommended next step

Do not rewrite either DOI solely on the basis of this transient 503 result. If a fresh check is desired, rerun only the failed link-check job after explicit authorization; if the same 503 responses persist, investigate the publisher endpoints and decide whether the workflow should treat selected 5xx responses as inconclusive or whether a stable canonical URL is available. Any workflow-policy change is a separate change and requires separate approval.

**Repository state at verification:** `main` remained at `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`; the checked work branch remained at `8fd8ee9f682de3f4c1b70a8cade809266369dd13` before this note was saved.
