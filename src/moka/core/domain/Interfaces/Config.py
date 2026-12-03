from abc import ABC, abstractmethod
from pathlib import Path


class Config(ABC):

    @staticmethod
    @abstractmethod
    def load() -> "Config": ...

    @abstractmethod
    def save(self) -> None: ...

    @staticmethod
    def __validate_path(path: Path) -> bool:
        return path.exists()
