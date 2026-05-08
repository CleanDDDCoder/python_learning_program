# Python Learning Program

A beginner-first local Python practice curriculum with stable repository conventions, strict curriculum validation, reference-solution CI, and a small learner-facing CLI.

## Quick Start

```bash
# Install the project in editable mode
pip install -e .

# List available lessons
pylearn list

# Run tests for a specific lesson
pylearn test 01-basics/01-functions

# Get hints for a lesson
pylearn hint 01-basics/01-functions
pylearn hint 01-basics/01-functions --level 2
```

## For Learners

Run tests from the repository root:

```bash
python -m pytest
```

Starter lessons are expected to fail until you edit the lesson's `lesson.py`.
To focus on one lesson, run:

```bash
pylearn test 01-basics/01-functions
```

The MVP includes 24 lessons across basics, functions and data, collections,
errors and files, testing, modules/protocols/fakes, and basic concurrency.

## For Contributors

See [CONTRIBUTING.md](CONTRIBUTING.md) for lesson authoring standards.

Run curriculum integrity checks before proposing a lesson change:

```bash
python -m pylearn.ci.validate_yaml
```
