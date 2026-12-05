from abc import ABC, abstractmethod
from typing import Any, Self

from moka.domain.enums.ConfigScope import ConfigScope


class Config(ABC):
    @classmethod
    @abstractmethod
    def load(cls, *args: Any, **kwargs: Any) -> Self | None: ...

    @abstractmethod
    def write(self) -> None: ...

    @property
    @abstractmethod
    def scope(self) -> ConfigScope: ...
