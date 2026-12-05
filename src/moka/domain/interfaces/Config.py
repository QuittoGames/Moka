from abc import ABC, abstractmethod
from typing import Any


class Config(ABC):
    """Common contract for materialized configuration data."""

    @abstractmethod
    def to_dict(self) -> dict[str, Any]:
        """Return a serializable copy of the configuration values."""
        ...
