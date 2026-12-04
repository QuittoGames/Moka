from pathlib import Path


class RegisteryService:
    """File creation and reading tools used by configuration persistence."""

    @staticmethod
    def read(path: Path) -> str | None:
        """Return the raw content of the file, or None when it does not exist."""
        ...

    @staticmethod
    def write(path: Path, content: str) -> None:
        """Write content to the file atomically, creating parent directories."""
        ...
