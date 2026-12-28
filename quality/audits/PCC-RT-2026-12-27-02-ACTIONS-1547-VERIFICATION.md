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

A subsequent read-only bibliographic investigation checked both DOI identities against independent scholarly metadata and accessible publisher/institutional records. The two source-file passages containing the citations were also read from the exact tested commit.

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

## 4. Interpretation of CI results

- The failure is isolated to two external DOI/publisher responses returning 503 in both attempts.
- The other two jobs succeeded in attempt 1 and remained successful; they were not rerun in attempt 2.
- The workflow job label mentions HTTP 403, but the actual failing responses in both attempts were 503. The configured accepted range includes 403 and does not include 503.
- Repetition across two attempts makes the observed 503 responses reproducible within these workflow runs, but does not establish that either DOI is permanently broken.
- The logs show that 414 of 416 link occurrences succeeded and that there were no timeouts.

## 5. Bibliographic and citation-context verification

Both DOI identifiers resolve to the intended scholarly works and match the descriptions in the tested Markdown files. The independent metadata and accessible records do not support changing either DOI.

### 5.1 Nature Human Behaviour DOI

Source file: `psychology/modules/M03/M03-06-return-to-previous-behaviour.md`, archived scientific note.

The DOI `10.1038/s41562-025-02312-4` identifies:

Riddell, H., Sedikides, C., Sivaramakrishnan, H., Wan, P., Maltagliati, S., Jackson, B., Thøgersen-Ntoumani, C., Gucciardi, D. F., & Ntoumanis, N. *A meta-analytic review and conceptual model of the antecedents and outcomes of goal adjustment in response to striving difficulties*. Nature Human Behaviour, 10(2), 317–332.

Verification:
- PubMed record identifies the DOI, article title, authors, and journal: https://pubmed.ncbi.nlm.nih.gov/41233533/
- The publisher-hosted article PDF contains the same DOI and title: https://www.nature.com/articles/s41562-025-02312-4.pdf
- University of York St John repository lists the DOI as the official URL and provides a published-version PDF: https://ray.yorksj.ac.uk/id/eprint/15905/

The source note characterizes this as research on goal adjustment and explicitly limits transfer to the case. That description is consistent with the publication's title and scope. The citation is bibliographically valid.

### 5.2 Springer DOI

Source file: `psychology/modules/M03/M03-17-control-responsibility-fear-of-letting-go.md`, separate research/methodological note.

The DOI `10.1007/s11031-018-9698-y` identifies:

Slemp, G. R., Kern, M. L., Patrick, K. J., & Ryan, R. M. (2018). *Leader autonomy support in the workplace: A meta-analytic review*. Motivation and Emotion, 42, 706–724.

Verification:
- Crossmark identifies the DOI, title, authors, and publication dates: https://crossmark.crossref.org/dialog/?doi=10.1007%2Fs11031-018-9698-y
- Springer-hosted article PDF contains the same DOI, title, authors, journal, and pagination: https://link.springer.com/content/pdf/10.1007/s11031-018-9698-y.pdf
- EBSCO metadata independently matches the title, journal, authors, and DOI: https://openurl.ebsco.com/contentitem/doi%3A10.1007%2Fs11031-018-9698-y

The source note describes the work as a meta-analysis of leader autonomy support in workplace settings and carefully limits the implication to balancing autonomy and control. That description matches the publication's subject. The citation is bibliographically valid.

### 5.3 Limits of the verification

The bibliographic identities and citation-to-description matches are supported. This investigation does not prove that the publisher landing pages will consistently return successful HTTP responses to GitHub Actions runners. Search-indexed publisher PDFs, Crossmark, PubMed, and institutional records are independent evidence of publication identity, not a successful live HTTP status check of every landing-page request from the runner environment.

**Conclusion:** do not replace or delete either DOI. The available evidence points to a link-checker/publisher-endpoint availability problem, not an incorrect bibliographic reference.

## 6. Actions taken / not taken

**Taken:**
- inspected run metadata, job summaries, and the complete failed-job logs for attempt 1;
- read the workflow configuration on the tested branch;
- after the user's explicit authorization, reran only the failed link-check job;
- inspected the completed second attempt and confirmed the same two 503 responses;
- checked the DOI identities and compared them with the exact citation contexts in both source files.

**Not taken:**
- no changes to either DOI reference or the source Markdown files;
- no changes to `.github/workflows/quality.yml`;
- no changes to repository settings, Actions configuration, or permissions;
- no changes to `main`;
- no PR, merge, branch creation, or branch deletion;
- no additional rerun after attempt 2.

## 7. Recommended next step

The bibliographic investigation is complete: both citations are valid and should remain unchanged. The remaining decision is whether the repository should continue treating publisher 503 responses as hard link-check failures or classify selected transient 5xx responses as inconclusive. This is a workflow-policy change, not a citation correction, and requires separate explicit authorization before implementation.

No further rerun is currently authorized.

## 8. Repository state and provenance

- The workflow run tested commit `8fd8ee9f682de3f4c1b70a8cade809266369dd13` on `work/pcc-retrieval-trace-2026-12-27`.
- The work branch was at `fac93223cf89ea8798eed18f681e3a5cffcf932d` before this verification note was updated.
- `main` remained at `dff87bec69c962133d9d8e5ce9a30b6bac3dbac9`.
- This note records both attempts and the bibliographic verification; it does not change the tested commit or upgrade the workflow result.
