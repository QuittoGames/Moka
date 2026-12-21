from ast import Not
import json
from multiprocessing import Value
import os
from pathlib import Path
from re import I
from tempfile import NamedTemporaryFile
from typing import Any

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


    # return json class type for client , for searchs in jsons
    @staticmethod
    def readJson(path: Path) -> str | Any:
        if not path.exists():
            return None
        if not path.is_file():
            raise NotAFileError(f"Path is not a file: {path}")

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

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

    @staticmethod
    def createFile(path:Path , name:str) -> None:
        if not path.exists() or not path.is_dir():
            raise ValueError("")

        if name is None:
            raise ValueError()

        with (path / name).open("w", encoding="utf-8") as file:
            return


    @staticmethod
    def createFileByContent(path:Path , name:str, content:str) -> None:
        if not path.exists() or not path.is_dir():
            raise ValueError("")

        if name is None:
            raise ValueError()

        with (path / name).open("w", encoding="utf-8") as file:
            json.dump(content, file, ensure_ascii=False, indent=4)
