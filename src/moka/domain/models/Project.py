from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, init=False)
class Project:
    name: str
    path: Path

    def __init__(self, name: str = "", path: Path | str | None = None) -> None:
        object.__setattr__(self, "name", name)
        object.__setattr__(self, "path", Path.cwd() if path is None else Path(path))
        self.__post_init__()

    def __post_init__(self) -> None:
        if self.name and not self.name.strip():
            raise ValueError("Project name cannot be empty.")

    @property
    def moka_path(self) -> Path:
        return self.path / ".moka"

    @property
    def tasks_path(self) -> Path:
        return self.moka_path / "tasks"

    def getTaskById(self, id: int) -> Path:
        path = self.tasks_path.absolute()
        if not (path.exists() and path.is_dir()):
            raise FileExistsError()

        taskPath: Path = path.joinpath(f"task{id}")

        if not (taskPath.exists() and taskPath.is_file()):
            # raise TaskNotExits()
            return Path()

        return taskPath.absolute()

    @property
    def config_path(self) -> Path:
        return self.moka_path / "config.json"

    @property
    def history_path(self) -> Path:
        return self.moka_path / "history" / "events.jsonl"
