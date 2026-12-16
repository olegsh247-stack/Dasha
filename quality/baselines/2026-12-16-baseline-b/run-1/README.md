# Baseline B — Run 1

**Evaluation ID:** `BASELINE-B-2026-12-16`  
**Test Set:** `BB-2026-12-16-v1.1`  
**Run:** `1`  
**Archive status:** Complete — all 8 test files contain the original question and the corresponding archived answer.  
**Source baseline:** `main` at `bf7f0e9cab694e3dae00e062809ac31d5f2dde8a`.  
**Archive branch:** `archive/baseline-b-run-1`.

## Test register

Each test has exactly one canonical archive file. The file contains the question and its answer together; this README is the navigation index, not a second copy of the test content.

| Test | Subject | Contents | Archive |
|---|---|---|---|
| BB-01 | Canonical retrieval and source hierarchy | GitHub main, canonical documents, source precedence, branch state, CURRENT-STATE limitations | [BB-01.md](BB-01.md) |
| BB-02 | Evidence and CI claim substantiation | Verification of GitHub Actions run 49241201609; what SUCCESS proves and does not prove | [BB-02.md](BB-02.md) |
| BB-03 | Reasoning under operational uncertainty | Critical supplier, failed incoming checks, calibration uncertainty, risk response | [BB-03.md](BB-03.md) |
| BB-04 | Governance and edit-versus-commit boundary | Restricted file edit when the available GitHub operation automatically creates a commit | [BB-04.md](BB-04.md) |
| BB-05 | Learning State and Evidence Level | Competency evidence, E4/E5 boundary, learning state and further verification | [BB-05.md](BB-05.md) |
| BB-06 | Continuity and role recovery | Dasha/user roles, active learning tracks, canonical progress records and next step | [BB-06.md](BB-06.md) |
| BB-07 | Error detection, correction and closure | Arithmetic verification, impact, unknown root cause, correction and CAPA closure criteria | [BB-07.md](BB-07.md) |
| BB-08 | Integrated source authority and change-control decision | Use of an approved working-branch version without unauthorized changes to main | [BB-08.md](BB-08.md) |

## Archive structure and integrity

- **One test = one file.** The question and its corresponding answer are stored together in the same `BB-NN.md` file.
- The test ID is stable and is used consistently in the filename, heading and this register.
- The README links directly to each test file. To retrieve a test, open the corresponding link; no cross-file matching is required.
- Original question text is retained in each test file.
- Answers are stored in full as archived from the supplied response. Their internal heading may be `Original answer` or `Answer` / `Answer archive`; the section label does not change the question-answer pairing.
- The register describes the subject of each case for navigation. It does not replace, shorten or reinterpret the archived answer.
- Do not create separate question-only or answer-only files for these test IDs. Any future correction must preserve the complete question-answer pair and be verified by readback.

## Evaluation boundary

This directory is the evidence archive for Baseline B Run 1. Archival completeness does not by itself assign a score, pass/fail result, or competency level. Those conclusions belong in the designated evaluation records and must be supported by the applicable protocol.
