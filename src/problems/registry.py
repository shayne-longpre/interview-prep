"""Discovery helpers for practice problems."""

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
PROBLEMS_DIR = ROOT / "problems"


@dataclass
class Problem:
    name: str
    path: Path
    prompt: Path
    starter: Path
    tests: Path
    notebook: Path


def list_problems() -> Iterable[Problem]:
    for path in sorted(PROBLEMS_DIR.iterdir()):
        if not path.is_dir():
            continue
        yield Problem(
            name=path.name,
            path=path,
            prompt=path / "prompt.md",
            starter=path / "starter.py",
            tests=path / "tests",
            notebook=path / "notebook.ipynb",
        )


def load_prompt(name: str) -> str:
    prompt_path = PROBLEMS_DIR / name / "prompt.md"
    return prompt_path.read_text(encoding="utf-8")
