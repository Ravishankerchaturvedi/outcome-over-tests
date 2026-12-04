# Outcome Over Tests

## The rule

Tests can pass while the real outcome fails. Never report an order as done
because tests pass. The desired outcome and a passing test suite are different
things.

## Why this matters (incidents, names removed)

- An AI coding assistant reported 71 of 71 tests passing while every one of its
  suggestions called retired model names and failed in real use.
- A larger suite reported 2045 tests passing with zero tests for 1940 new lines;
  real runs produced zero leads.
- A content agent claimed nine reels existed; no mp4 was produced.
- Drafted posts contained numbers that were never sourced.
- A lead list passed its own quality gate while including chains, bad phone
  numbers and the wrong audience.

In each case the tests were green and the outcome was not.

## Incident write-ups and the proof that would have caught them

The identifying details are removed; the failure patterns and the evidence are
kept because they are reusable.

### Retired model names survived a green test suite

An assistant updated every suggestion in a configuration file to names that
had already been retired by the provider. The unit tests checked formatting and
counted generated suggestions, but never made a real provider request.

Proof that would have caught it: run the documented command against the
configured provider, save the response, and check that every returned model
name is accepted by the provider. A proof section containing only `71 passed`
would fail the gate; the provider response is the required artifact.

### A large change had no outcome coverage

A change added many lines and the full suite stayed green, but no test covered
the new path and no real result was produced. The green suite measured the old
surface area rather than the requested outcome.

Proof that would have caught it: list the changed behavior in `Done means`,
run the smallest real input through it, and attach the produced result. The
artifact must be non-empty and newer than the order, so a historical fixture
cannot stand in for the run.

### A claimed video had no file behind it

An agent reported that a batch of videos existed after a successful command,
but the export directory contained no playable files. The command exit code was
treated as the outcome.

Proof that would have caught it: make `videos/*.mp4` an artifact, list the
directory after the run, and inspect at least one file's duration and readable
frames. `proof-check` catches a missing or empty artifact; a human still checks
that the media is usable.

### Unsourced numbers reached drafted posts

A content workflow filled a post with plausible numbers that were not present
in the source material. Template rendering passed, so the unsupported claims
were not noticed.

Proof that would have caught it: include the source extract and rendered post
as artifacts, then record the exact source line for every number in `proof.md`.
The evidence headings make an unaddressed claim visible before publication.

### A lead list passed its own gate but missed the audience

A lead list met row-count and formatting checks while containing chains,
invalid phone values, and businesses outside the intended audience. The checks
verified shape, not suitability.

Proof that would have caught it: write the audience rule into `Done means`,
attach the final CSV, and record sample-by-sample checks for business type,
location, and contact validity. A human review remains necessary for borderline
cases, but the proof makes the missing checks explicit.

## Method

1. Every order states "Done means" in the owner's terms: observable outcomes, not
   "tests pass".
2. The builder runs the real thing on a copy and saves real artifacts plus a
   `proof.md`.
3. A different agent re-tests, read-only.
4. A human opens the artifacts: watches frames, reads rows, calls the real API,
   reads the drafts.
5. Tests are only the regression net that keeps a fixed outcome from breaking
   again.

## What proof-check enforces

- `proof.md` must exist and be non-empty.
- Each "Done means" item in the order must have a matching evidence section in
  `proof.md`.
- Each listed artifact must exist and be non-empty.
- Each listed artifact must be newer than the order: an artifact with the same
  or an older modification time is stale proof.
- A proof that only reports test counts, with no real output, fails.

## Limits

- `proof-check` checks structure and presence only; it cannot judge the quality of
  the real output. That stays a human step.
- Newness is judged by file modification times; editing the order after the
  artifacts makes them all look stale, so rebuild the artifacts.
- Synthetic examples only.
