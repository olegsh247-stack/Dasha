# CI Runner Dispatch Diagnosis — 2026-12-31

**Result:** `RUNNER_DISPATCH_FAILURE_CONFIRMED`  
**Validation status:** `NOT ASSESSABLE` — no workflow steps executed.  
**Repository:** `olegsh247-stack/Dasha`  
**Branch:** `work/pcc-retrieval-trace-2026-12-27`  
**Commit under test:** `184dd50de946bfdd8e774db27da63df6567d1b4a`  
**Main at inspection:** `cdc1e93aff699da7e859f34ef146d6cc4828aae9`  
**Workflow:** `.github/workflows/quality.yml` (`Repository quality`, workflow ID `416290434`)  
**Run:** [52935738191](https://github.com/olegsh247-stack/Dasha/actions/runs/52935738191)

## 1. Scope and actions

Read-only diagnosis of the failed GitHub Actions workflow, followed by one additional retry of the three failed jobs after checking GitHub's public incident record. No workflow YAML, repository settings, runner configuration, branch protection, secrets, or permissions were changed. No PR was created. No changes were made to `main`.

The retry was authorized by the user's request to diagnose the runner-start problem and the preceding authorization to rerun CI on this working branch.

## 2. Repository and workflow state

- The working branch HEAD was `184dd50de946bfdd8e774db27da63df6567d1b4a`.
- The `main` HEAD remained `cdc1e93aff699da7e859f34ef146d6cc4828aae9`.
- GitHub compare reported the working branch `ahead` by 182 commits and `behind` by 0.
- Workflow state: `active`.
- Both the `main` and working-branch versions of the quality workflow use `runs-on: ubuntu-latest` for all three jobs.
- The Markdown and link jobs are materially the same in both versions. The branch's repository-invariants job has an additional manifest-pairing preflight and full checkout; this cannot explain all three jobs failing before any runner was assigned.

Workflow blob SHAs:
- `main`: `2181ac65fe6dfce838fe1fa7149ff19e463bca20`
- working branch: `8ada7f25e9d7cd8858e68f37e2499692bb25d814`

## 3. Run evidence

Run `52935738191`, commit `184dd50...`:

| Attempt | Result | Evidence |
|---|---|---|
| 1 | Failed before execution | Previously inspected job records showed no runner assignment and no steps. |
| 2 | Failed before execution | All three jobs completed as failures without runner assignment or steps. |
| 3 | Failed before execution | Started `2026-12-31T10:13:21Z`; all three jobs completed by `10:13:30Z`. |

Attempt 3 job records:
- `Check Markdown links (HTTP 403 inconclusive)`: job `163923685426`, runner_id `0`, empty runner name, runner_group_id `0`, empty runner group name, zero steps.
- `Validate manifest and curriculum invariants`: job `163923685656`, runner_id `0`, empty runner name, runner_group_id `0`, empty runner group name, zero steps.
- `Markdown lint (baselines excluded)`: job `163923685944`, runner_id `0`, empty runner name, runner_group_id `0`, empty runner group name, zero steps.

GitHub's job API returned empty step arrays. No job logs were available because no runner executed the jobs. Consequently, Markdown lint, link checking, manifest validation, and the new pairing preflight have not been evaluated by this run.

## 4. Historical control comparison

Two runs on the same branch provide a useful before/after comparison:

- Successful run `52783015071` at `2026-12-30T15:40:17Z`: all three jobs received distinct GitHub-hosted runner IDs (`1000013858`, `1000013860`, `1000013859`) and executed 6, 5, and 7 steps respectively.
- Failed run `52785197894` at `2026-12-30T15:52:12Z`: all three jobs had runner_id `0`, empty runner names, and zero steps.

This establishes that the workflow had recently executed successfully, then began failing at the runner-assignment stage. It does not prove the current failure's exact backend cause.

## 5. External incident correlation

GitHub Status reported two relevant Actions incidents on 2026-12-30:

1. **Delays in Actions runner group updates** — investigating from 12:13 UTC, resolved at 16:21 UTC. The first observed pre-run failure in this branch occurred at 15:52 UTC, during this incident.
2. **Run start delays for Actions runners** — investigating from 20:05 UTC on 2026-12-30. GitHub stated that delayed assignments were caused by a backlog of runner update events awaiting processing. At 00:11 UTC on 2026-12-31, GitHub said the backlog had cleared on all but one partition; the incident was marked resolved at 00:19 UTC. A further branch run at 20:15 UTC failed before runner assignment. The later retries at 09:00 and 10:13 UTC on 2026-12-31 also failed at the same stage.

Sources:
- https://www.githubstatus.com/
- https://github.com/actions/runner/issues/4970

The timing and exact failure signature strongly support a GitHub Actions runner-dispatch/scheduling problem. However, the public incident is marked resolved, and the available evidence cannot prove that the repository is still affected by the same incident or identify a repository/account-specific cause. Current public status reports Actions operational.

## 6. Findings and limits

**Confirmed**
- The three jobs in attempt 3 were not assigned runners.
- No job steps ran and no content-level CI checks were performed.
- The workflow uses the standard `ubuntu-latest` label in all jobs.
- The same workflow had successful hosted-runner executions shortly before the failures.
- The same pre-assignment failure pattern occurred across all three jobs and multiple attempts.

**Strongly supported diagnosis**
- Failure occurs upstream of job execution, in runner assignment/dispatch or the associated GitHub Actions scheduling path.
- Editing the workflow's lint, link, or Python validation commands would not address the observed failure signature.

**Not established**
- The precise current GitHub backend root cause for this repository.
- Whether the account/repository is still on an affected internal partition.
- Whether billing, an account-level runner policy, or a GitHub-side routing record contributes. The available read-only connector did not expose the necessary account-level Actions administration/support diagnostics.

## 7. Decision

- Do **not** change `.github/workflows/quality.yml`, runner labels, repository settings, or permissions on the basis of these results.
- Do **not** classify any content checks as failed; their result is `NOT ASSESSABLE`.
- Stop repeated retries for now. Attempt 3 did not recover runner assignment.
- Next diagnostic step: use GitHub Support with run URL `https://github.com/olegsh247-stack/Dasha/actions/runs/52935738191`, commit SHA `184dd50de946bfdd8e774db27da63df6567d1b4a`, and job IDs `163923685426`, `163923685656`, `163923685944`. Ask GitHub to inspect runner dispatch/partition routing for the repository at `2026-12-31T10:13:21Z`–`10:13:30Z` UTC.
- After GitHub confirms recovery or provides a diagnosis, run CI again and inspect actual step logs before changing project files.

## 8. Provenance

- GitHub branch and run metadata: Retrieved and inspected through the connected GitHub integration.
- `.github/workflows/quality.yml` on `main` and the working branch: Retrieved and Loaded; compared for runner configuration and job differences.
- `professional-learning-system/core/governance.md`: Retrieved, Loaded, and Used for action authorization and change boundaries.
- `professional-learning-system/core/knowledge-management.md`: Retrieved, Loaded, and Used for source/version/provenance discipline.
- GitHub Status and Actions runner issue: external public sources retrieved and used for incident correlation.
- No local clone was created. No workflow execution was claimed beyond the API-observed job states.
