# Codegen Breakdown

This file was pre-seeded by the codegen harness (`cmd/taskgen`). Edit in place with literal GitHub task-list checkboxes. Runner guards recognize `- [ ]` and `- [x]` lines only; do not replace this checklist with emoji bullets or prose status notes.


- [x] M1: Repository and Standards
  - [x] Create root project files: `pyproject.toml`, `README.md`, `LICENSE`, `CONTRIBUTING.md`, `.gitignore`, and `curriculum.yaml`.
  - [x] Configure package metadata, pytest discovery, ruff formatting, ruff linting, and Python baseline policy.
  - [x] Create the required `lessons/`, `solutions/`, and `pylearn/` trees.
  - [x] Document lesson folder, module, metadata, hints, tests, and solution conventions in `CONTRIBUTING.md`.
  - [x] Create the first three sample lessons and reference solutions.
- [x] M2: Curriculum Integrity CI
  - [x] Implement strict validation for `curriculum.yaml`, `lesson.yaml`, and `hints.yaml`.
  - [x] Implement unsolved-state validation for `test-fail` and `import-fail` lessons.
  - [x] Implement accidental-passing detection based on pedagogical tests.
  - [x] Implement solved-state solution overlay validation.
  - [x] Implement repository-wide ruff format and lint checks.
  - [x] Implement pytest collection validation, root discovery validation, and the M2 pytest outcome classifier.
- [x] M3: Beginner Curriculum
  - [x] Create beginner lessons for `01-basics`, `02-functions-and-data`, `03-collections`, and `04-errors-and-files`.
  - [x] Create at least 16 beginner exercises across those tracks.
  - [x] Add task comments, hints, tests, metadata, and single-file reference solutions for every beginner lesson.
- [x] M4: Testing, Modules, Protocols, and Fakes
  - [x] Create lessons for `05-testing` and `06-modules-protocols-and-fakes`.
  - [x] Create at least 6 exercises across those tracks.
  - [x] Add lessons covering pytest assertions, pytest parametrization, import boundaries, dependency injection, fake dependencies, and `typing.Protocol` where appropriate.
- [x] M5: Basic Concurrency and Async
  - [x] Create `07-basic-concurrency/01-threads-and-queues`.
  - [x] Create `07-basic-concurrency/02-asyncio-tasks-and-cancellation`.
  - [x] Create at least 2 deterministic concurrency or async exercises.
  - [x] Use explicit synchronization such as queues, events, locks, tasks, cancellation, or timeouts as safety guards.
- [x] M6: CLI MVP
  - [x] Implement `pylearn list`.
  - [x] Implement `pylearn test <lesson>`.
  - [x] Implement `pylearn hint <lesson>`.
  - [x] Implement `pylearn hint <lesson> --level N`.
  - [x] Add console-script entry point and `python -m pylearn` fallback.
  - [x] Implement cross-platform path normalization.
  - [x] Implement learner-facing pytest output parsing.
- [x] M7: MVP Release
  - [x] Confirm at least 24 exercises exist.
  - [x] Confirm beginner and early intermediate curriculum coverage.
  - [x] Confirm solved-state CI passes and unsolved-state CI is valid.
  - [x] Finalize public README, contribution guide, and MVP release tag.
Guard artifact path: `specs/breakdown-v1.md`