"""Pacote de exceções do domínio da aplicação Moka.

Exceções customizadas seguindo o padrão Java de uma classe por arquivo.
"""

from moka.domain.exceptions.NotAFileError import NotAFileError
from moka.domain.exceptions.FileAlreadyExistsError import FileAlreadyExistsError
from moka.domain.exceptions.InvalidPathError import InvalidPathError

__all__ = [
    "NotAFileError",
    "FileAlreadyExistsError",
    "InvalidPathError",
]
