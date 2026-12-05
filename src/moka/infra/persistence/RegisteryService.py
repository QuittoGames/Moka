import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from moka.domain.exceptions.NotAFileError import NotAFileError


class RegisteryService:
    """Low-level text file operations used by persistence services."""

    @staticmethod
    def read(path: Path) -> str | None:
        if not path.exists():
            return None
        if not path.is_file():
            raise NotAFileError(f"Path is not a file: {path}")

        with path.open("r", encoding="utf-8") as file:
            return file.read()

    @staticmethod
    def write(path: Path, content: str) -> None:
        """Atomically replace a UTF-8 text file, creating its parent directory."""
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path: Path | None = None

        try:
            with NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=path.parent,
                prefix=f".{path.name}.",
                suffix=".tmp",
                delete=False,
            ) as temporary_file:
                temporary_path = Path(temporary_file.name)
                temporary_file.write(content)
                temporary_file.flush()
                os.fsync(temporary_file.fileno())

            os.replace(temporary_path, path)
        except OSError:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)
            raise
