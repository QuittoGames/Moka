from pathlib import Path

from moka.domain.exceptions.NotAFileError import NotAFileError


class RegisteryService:
    """File creation and reading tools used by configuration persistence."""

    @staticmethod
    def read(path: Path) -> str | None:
        if not path.exists():
            return None
        elif not path.is_file():
            raise NotAFileError(f"Path is not a file: {path}")

        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    @staticmethod
    def write(path: Path, content: str) -> None:
        """Write content to the file atomically, creating parent directories."""
        ...
