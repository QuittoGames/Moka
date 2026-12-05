from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Project:
    name: str
    path: Path

    @property
    def moka_path(self) -> Path:
        return self.path / ".moka"

    @property
    def tasks_path(self) -> Path:
        return self.moka_path / "tasks.json"

    @property
    def config_path(self) -> Path:
        return self.moka_path / "config.json"

    @property
    def history_path(self) -> Path:
        return self.moka_path / "history.jsonl"
