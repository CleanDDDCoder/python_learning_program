# Contributing to Python Learning Program

Thank you for your interest in contributing lessons to the Python Learning Program!

## Lesson Folder Structure

Each lesson lives in its own directory under `lessons/<track-id>/<lesson-id>/`:

```
lessons/<track-id>/<lesson-id>/
├── lesson.py      # The file learners edit
├── test_lesson.py # Pedagogical tests
├── lesson.yaml    # Lesson metadata
└── hints.yaml     # Learner hints
```

## Solution Structure

Solutions live in parallel directories under `solutions/<track-id>/<lesson-id>/`:

```
solutions/<track-id>/<lesson-id>/
└── lesson.py      # Reference solution (single file only for MVP)
```

## Required Files

### lesson.yaml Schema (MVP)

```yaml
title: <learner-facing title>
unsolved_state: test-fail  # or import-fail
concepts:
  - <concept-slug-1>
  - <concept-slug-2>
difficulty: beginner  # or intermediate
infrastructure_tests: []  # optional list of test function names
```

### hints.yaml Schema (MVP)

```yaml
hints:
  - level: 1
    category: concept  # concept, implementation, debugging, testing
    text: <learner-facing hint>
```

## Lesson Authoring Standards

### Task Comments in lesson.py

Task comments must:
1. State what the learner should implement
2. Avoid revealing the full solution
3. Avoid relying on hidden side effects
4. Align with the first failing pedagogical test
5. Be understandable without opening the reference solution

### Tests

Tests must:
1. Use clear pytest assertions
2. Avoid asserting incidental implementation details unless the lesson is explicitly about that detail
3. Include readable parametrized test IDs where helpful
4. Distinguish success-path and failure-path behavior when the concept requires it
5. Avoid external network access
6. Avoid arbitrary sleeps as a primary correctness mechanism

### Hints

Hints must:
1. Progress from conceptual to implementation-specific
2. Avoid copying full reference solution code
3. Be addressable by numeric level
4. Remain useful when the learner runs `pylearn hint`

## Solution Rules

- Each solution is a single `lesson.py` file
- No additional `.py` files are allowed in an MVP solution directory
- Solutions must pass all pedagogical tests
- Solutions must not import files that are unavailable to learners

## Curriculum Configuration

Add lessons to `curriculum.yaml` following this schema:

```yaml
version: 1
tracks:
  - id: <track-id>
    title: <track title>
    difficulty: beginner  # or intermediate
    lessons:
      - <lesson-id-1>
      - <lesson-id-2>
```

## Running Tests

```bash
# Run all learner-facing tests
python -m pytest

# Run tests for a specific lesson
python -m pytest lessons/<track-id>/<lesson-id>

# Run with verbose output
python -m pytest -v lessons/<track-id>/<lesson-id>

# Run full curriculum integrity checks, including solved-state overlay
python -m pylearn.ci.validate_yaml
```

## CLI Commands

```bash
# List all available lessons
pylearn list

# Run tests for a lesson
pylearn test <track-id>/<lesson-id>

# Get hints for a lesson
pylearn hint <track-id>/<lesson-id>
pylearn hint <track-id>/<lesson-id> --level 2
```
