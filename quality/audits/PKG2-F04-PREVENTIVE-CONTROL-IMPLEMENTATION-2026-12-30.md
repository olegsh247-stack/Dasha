# PKG2-F04 Follow-up — Preventive Manifest Pairing Control

**Record ID:** `PKG2-F04-PC-2026-12-30-01`  
**Date:** 2026-12-30  
**Status:** `IMPLEMENTED — CI CONTROL VERIFIED`  
**Scope:** Dasha repository only; Professional Learning System manifest dependency integrity.  
**Implementation commit:** `5d281d7f856c20c39e6b120bef2c2f345b621a98`  
**CI run:** [52782082758](https://github.com/olegsh247-stack/Dasha/actions/runs/52782082758)

## 1. Reason for follow-up

The retrospective PKG2-F04 incident review found that a manifest-managed file could be changed without an accompanying update to `professional-learning-system/manifest.json`. The existing fingerprint validator detected a stale value only when the repository-quality workflow ran. The missing explicit control was a paired-update preflight.

This follow-up implements that control. It does not rewrite the historical incident result or imply that the control existed during the 2026-12-21 incident.

## 2. Implemented changes

All changes were made in the existing branch `work/pcc-retrieval-trace-2026-12-27`.

| File | Change |
|---|---|
| `.github/workflows/quality.yml` | The repository-invariants job now fetches full Git history, runs a paired-update preflight over the pushed / pull-request revision range, then runs the existing full fingerprint and curriculum checks. |
| `scripts/check_manifest_pairing.py` | Compares changed paths in the revision range with the managed component path map. If one or more managed files changed without `professional-learning-system/manifest.json` in the same range, it fails with the exact changed paths. |
| `scripts/manifest_component_paths.json` | Establishes one shared mapping of all 27 manifest component IDs to paths. Both the preflight and existing fingerprint validator read this file, avoiding duplicate path maps. |
| `professional-learning-system/manifest.json` | Updated the `quality_workflow` Git blob fingerprint to match the revised workflow. |

The preflight is deliberately separate from the existing fingerprint validator:
- the preflight checks that a manifest update accompanies any changed managed component;
- the existing validator checks that every recorded fingerprint is actually correct.

A paired but incorrect manifest update therefore still fails the full invariant check.

## 3. Verification

### 3.1. Isolated behavior check

The preflight logic was exercised in a temporary local Git repository:
- managed component changed without manifest update: exit code `1`, explicit error naming the changed path;
- managed component and manifest changed in the same revision range: exit code `0`.

The temporary repository was isolated; no Dasha or external project data was changed by this check.

### 3.2. Live GitHub Actions run

The implementation commit `5d281d7f856c20c39e6b120bef2c2f345b621a98` triggered [Repository quality run 52782082758](https://github.com/olegsh247-stack/Dasha/actions/runs/52782082758).

All three configured jobs completed successfully:
- Markdown lint — SUCCESS;
- Markdown link check — SUCCESS (HTTP 403 remains accepted and therefore does not prove reachability of every external link);
- Validate manifest and curriculum invariants — SUCCESS.

Within the invariant job, both:
- **Require paired manifest updates** — SUCCESS;
- **Validate manifest fingerprints and lesson sequences** — SUCCESS.

The run completed with conclusion `success` on the exact implementation commit.

### 3.3. Readback

After the commit, the following files were fetched again from GitHub and their blob SHAs matched the created objects:

| File | Read-back blob SHA |
|---|---|
| `scripts/check_manifest_pairing.py` | `0e68f3b52ac913f88100e7384aa54af7584ba516` |
| `scripts/manifest_component_paths.json` | `4bbf25e19a3c4736c8d60e45f14aa4f0581f5369` |
| `.github/workflows/quality.yml` | `8ada7f25e9d7cd8858e68f37e2499692bb25d814` |
| `professional-learning-system/manifest.json` | `fc668dfc11412b574e93344798da7670a5dc958e` |

The branch HEAD was verified as `5d281d7f856c20c39e6b120bef2c2f345b621a98`.

## 4. Control boundary and limitations

- This is a **CI-time paired-update gate**, not a local pre-commit or pre-push hook. It detects an unpaired change when the workflow runs after a push or for a pull request; it does not prevent a local commit from being created.
- For `workflow_dispatch` and an initial push without a comparable base revision, the paired-range preflight reports a skip. The full fingerprint validator still runs and detects stale or missing fingerprints in the checked tree.
- The control depends on the repository-quality workflow executing. No repository settings, branch protections, Actions permissions, or bypass controls were changed.
- This verifies the Professional Learning System manifest component map. It does not establish universal dependency tracking for arbitrary files or every future manifest type.
- A new failure scenario was tested in an isolated local Git repository, not by deliberately pushing a broken commit to Dasha. The live CI run verifies the passing paired-update path and full fingerprint validation.
- The control does not resolve missing contemporaneous Governance authorization or original Workflow recipient acknowledgement for the historical incident.

## 5. Disposition

**Preventive-control gap:** `CLOSED — CI PAIRED-UPDATE CONTROL IMPLEMENTED AND VERIFIED`.

**Historical PKG2-F04 incident:** remains `CLOSED — LIMITED OPERATIONAL CASE VERIFIED`; its original retrospective limitations remain intact.

This follow-up supports a narrow operational Error Management improvement. It does not establish system-wide M3/M4 maturity, complete Governance/Workflow integration, or platform-level enforcement. No competency level or Learning State changed.

## 6. Persistence and change control

- Repository: `olegsh247-stack/Dasha`
- Branch: `work/pcc-retrieval-trace-2026-12-27`
- Implementation commit: `5d281d7f856c20c39e6b120bef2c2f345b621a98`
- This record is being saved to the same existing branch under `quality/audits/` under the standing Governance §6 authorization for audit/test/review records and required commits.
- No PR, merge, main update, new branch, deployment, settings change, or external-project operation was performed.
