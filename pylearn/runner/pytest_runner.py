"""Pytest execution and outcome classification."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PytestOutcome:
    """A classified pytest run for one lesson."""

    returncode: int
    stdout: str
    stderr: str
    import_or_collection_error: bool
    failing_nodes: tuple[str, ...]
    failure_count: int

    @property
    def passed(self) -> bool:
        """Whether all collected learner-facing tests passed."""
        return (
            self.returncode == 0
            and self.failure_count == 0
            and not self.import_or_collection_error
        )


def run_lesson_pytest(root: Path, lesson_dir: Path) -> PytestOutcome:
    """Run pytest for a single lesson and classify the result using JUnit XML."""
    with tempfile.TemporaryDirectory() as tmp:
        report_path = Path(tmp) / "pytest-report.xml"
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                str(lesson_dir.relative_to(root)),
                "--junitxml",
                str(report_path),
            ],
            cwd=root,
            text=True,
            capture_output=True,
            check=False,
        )
        return _classify(
            completed.returncode, completed.stdout, completed.stderr, report_path
        )


def _classify(
    returncode: int, stdout: str, stderr: str, report_path: Path
) -> PytestOutcome:
    failing_nodes: list[str] = []
    failure_count = 0
    import_or_collection_error = False

    if report_path.is_file():
        tree = ET.parse(report_path)
        root = tree.getroot()
        testcases = root.findall(".//testcase")
        for testcase in testcases:
            node = _node_id(testcase)
            failures = testcase.findall("failure")
            errors = testcase.findall("error")
            if failures:
                failure_count += len(failures)
                failing_nodes.append(node)
            if errors:
                failure_count += len(errors)
                failing_nodes.append(node)
                import_or_collection_error = True

        if not testcases and returncode != 0:
            import_or_collection_error = True
    elif returncode != 0:
        import_or_collection_error = True

    return PytestOutcome(
        returncode=returncode,
        stdout=stdout,
        stderr=stderr,
        import_or_collection_error=import_or_collection_error,
        failing_nodes=tuple(failing_nodes),
        failure_count=failure_count,
    )


def _node_id(testcase: ET.Element) -> str:
    classname = testcase.attrib.get("classname", "")
    name = testcase.attrib.get("name", "unknown")
    return f"{classname}.{name}".strip(".")
