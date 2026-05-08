#!/usr/bin/env python3
"""Run the MVP curriculum integrity verifier."""

from pylearn.ci.validate_yaml import main

if __name__ == "__main__":
    raise SystemExit(main(["--skip-ruff"]))
