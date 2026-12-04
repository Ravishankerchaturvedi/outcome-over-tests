# Changelog

## 0.1.5 — 2026-12-04

Added names-removed incident write-ups to the playbook, each paired with the
observable proof that would have exposed the failure.

## 0.1.4 — 2026-12-03

Artifact freshness is now strict: an artifact must have a modification time later than its order, so same-timestamp proof is rejected as stale.

## 0.1.3 — 2026-12-02

`proof-check --json` emits one machine-readable result for CI and AI agents while preserving the existing exit codes.

## 0.1.2 — 2026-11-25

`proof-check --snippet` prints a paste-ready rule for a repo's `AGENTS.md` or `CLAUDE.md` that makes a coding
agent write "Done means" and a proof before claiming done.

## 0.1.1 — 2026-11-20

Each listed artifact must now be newer than the order: an artifact older than the order fails as stale proof.

## 0.1.0 — 2026-10-30

Initial release.
