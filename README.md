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

## For Contributors

See [CONTRIBUTING.md](CONTRIBUTING.md) for lesson authoring standards.