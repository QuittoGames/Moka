"""Exceção lançada quando o path existe mas não aponta para um arquivo."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path


class NotAFileError(Exception):
    """Exceção lançada quando o path existe mas não aponta para um arquivo.

    Este erro é levantado quando uma operação requer um arquivo regular,
    mas o caminho fornecido é um diretório, link simbólico para diretório,
    ou outro tipo de entrada especial do sistema de arquivos.
    """

    MSG_DIRECTORY = "é um diretório, não um arquivo"
    MSG_NOT_A_FILE = "existe mas não é um arquivo regular"
    MSG_FORMAT = "'{}' {}"

    def __init__(self, path: Path | str, is_directory: bool = False) -> None:
        self._path = path
        self._is_directory = is_directory

        suffix = self.MSG_DIRECTORY if is_directory else self.MSG_NOT_A_FILE
        self._message = self.MSG_FORMAT.format(path, suffix)

        super().__init__(self._message)

    @property
    def path(self) -> Path | str:
        return self._path

    @property
    def is_directory(self) -> bool:
        return self._is_directory

    @property
    def message(self) -> str:
        return self._message

    def __str__(self) -> str:
        return self._message
