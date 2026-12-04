from abc import ABC, abstractmethod

from moka.domain.enums.ConfigScope import ConfigScope


class Config(ABC):
    @staticmethod
    @abstractmethod
    def load() -> "Config": ...

    @abstractmethod
    def write(self) -> None: ...

    @property
    @abstractmethod
    def scope(self) -> ConfigScope: ...
