from pathlib import Path


def read_nonempty_lines(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip()]


def first_line(path):
    return Path(path).read_text(encoding="utf-8").splitlines()[0]
