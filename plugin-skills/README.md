# Portable Plugin Skills

This directory contains compact instructions intended to travel with Dasha across ChatGPT contexts. They are portable operational mirrors, not a substitute for canonical repository records or the full learning archive.

## Source authority

- Each Skill declares `source_of_truth` in its YAML frontmatter.
- The canonical source path is recorded again in [manifest.json](manifest.json).
- The canonical GitHub repository is authoritative. A portable copy must not silently override its source.

## Metadata and versions

Every portable Skill uses `name`, `version`, `description`, and `source_of_truth` frontmatter fields. The manifest records the same metadata plus the Git blob SHA-1 fingerprint.

Version 1 for Onboarding and Continuity is the first explicit metadata baseline, not a claim that the documents were newly created. Increment a version when the portable instruction changes materially. The repository quality workflow checks metadata, fingerprints, and the Personality mirror body against its canonical charter.
