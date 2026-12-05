"""Exceção lançada quando um arquivo já existe em um local esperado."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path


class FileAlreadyExistsError(Exception):
    """Exceção lançada quando um arquivo já existe em um local esperado."""

    MSG_FORMAT = "'{}' já existe"

    def __init__(self, path: Path | str, message: str | None = None) -> None:
        self._path = path
        self._message = message or self.MSG_FORMAT.format(path)
        super().__init__(self._message)

    @property
    def path(self) -> Path | str:
        return self._path
