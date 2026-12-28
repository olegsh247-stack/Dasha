# PCC-RT-2026-12-27-02 — GitHub Actions run 1547 verification

**Record type:** CI verification note  
**Date checked:** 2026-12-28  
**Repository:** `olegsh247-stack/Dasha`  
**Branch:** `work/pcc-retrieval-trace-2026-12-27`  
**Commit under test:** `8fd8ee9f682de3f4c1b70a8cade809266369dd13`  
**Workflow run:** [Repository quality #1547](https://github.com/olegsh247-stack/Dasha/actions/runs/52262141462)  
**Run ID:** `52262141462`  
**Latest attempt:** 2  
**Overall conclusion:** `FAILURE` — only the Markdown link-check job failed in both attempts.

## 1. Scope and method

The initial inspection was read-only and covered the workflow-run metadata, job summaries, complete failed-job logs, and the workflow configuration on the tested branch. After the user explicitly authorized retrying only the failed job, GitHub reran that single job. The second attempt was then checked by reading the run metadata, latest-attempt job summaries, and complete logs for the retried job.

The workflow file `.github/workflows/quality.yml` runs on `push`, `pull_request`, and `workflow_dispatch`. The link checker accepts HTTP status ranges `100..=103,200..=299,403`; other statuses fail the job.

## 2. Job results

| Job | Attempt 1 | Attempt 2 |
|---|---|---|
| Markdown lint (baselines excluded) | SUCCESS | SUCCESS — not rerun |
| Validate manifest and curriculum invariants | SUCCESS | SUCCESS — not rerun |
| Check Markdown links (HTTP 403 inconclusive) | FAILURE | FAILURE — rerun |

Attempt 2 reran only the previously failed link-check job. The two successful jobs were not rerun.

## 3. Exact failure evidence

### Attempt 1

The failed job checked 416 link occurrences / 281 unique URLs: 414 successful, 2 errors, 0 timeouts, 28 redirects.

Both errors were HTTP `503 Service Unavailable`, not HTTP 403:

1. `psychology/modules/M03/M03-06-return-to-previous-behaviour.md`, line 179, column 272  
   `https://doi.org/10.1038/s41562-025-02312-4`  
   DOI resolver redirected to `https://www.nature.com/articles/s41562-025-02312-4`, which returned 503.

2. `psychology/modules/M03/M03-17-control-responsibility-fear-of-letting-go.md`, line 181, column 183  
   `https://doi.org/10.1007/s11031-018-9698-y`  
   DOI resolver redirected to `http://link.springer.com/10.1007/s11031-018-9698-y`, which returned 503.

### Attempt 2

The retried job again checked 416 link occurrences / 281 unique URLs: 414 successful, 2 errors, 0 timeouts, 28 redirects.

The same two DOI endpoints returned HTTP `503 Service Unavailable`, with the same redirects and source-file locations. Lychee exited with code 2. The run log reports no other link-check errors.

## 4. Interpretation and limits

- The failure is isolated to two external DOI/publisher responses returning 503 in both attempts.
- The other two jobs succeeded in attempt 1 and remained successful; they were not rerun in attempt 2.
- The workflow job label mentions HTTP 403, but the actual failing responses in both attempts were 503. The configured accepted range includes 403 and does not include 503.
- Repetition across two attempts makes the observed 503 responses reproducible within these workflow runs, but does not establish that either DOI is permanently broken, that the cited publication is unavailable, or that the Markdown reference is incorrect.
- The logs show that 414 of 416 link occurrences succeeded and that there were no timeouts.
- No independent bibliographic verification or stable-availability check of the two publisher endpoints was performed.

## 5. Actions taken / not taken

**Taken:**
- inspected run metadata, job summaries, and the complete failed-job logs for attempt 1;
- read the workflow configuration on the tested branch;
- after the user's explicit authorization, reran only the failed link-check job;
- inspected the completed second attempt and confirmed the same two 503 responses.

**Not taken:**
- no changes to either DOI reference or the source Markdown files;
- no changes to `.github/workflows/quality.yml`;
- no changes to repository settings, Actions configuration, or permissions;
- no changes to `main`;
- no PR, merge, branch creation, or branch deletion;
- no additional rerun after attempt 2.

## 6. Recommended next step

Do not rewrite either DOI solely on the basis of these 503 responses. The next useful step is a read-only bibliographic and endpoint investigation of the two cited publications: establish that each DOI identifies the intended work, check the resolver and publisher landing page independently, and distinguish a valid citation with an intermittently unavailable publisher endpoint from a genuinely incorrect reference.

Only after that investigation should a workflow-policy change be considered. Treating selected 5xx responses as inconclusive or changing canonical URLs would be a separate implementation decision and requires separate authorization. No further rerun is currently authorized.

## 7. Repository state and provenance

- The workflow run tested commit `8fd8ee9f682de3f4c1b70a8cade809266369dd13` on `work/pcc-retrieval-trace-2026-12-27`.
- At the time of this update, the work branch was at `fac93223cf89ea8798eed18f681e3a5cffcf932d`.
- `main` remained at `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.
- This note records both attempts; it does not change the tested commit or upgrade the workflow result.
