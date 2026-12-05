from dataclasses import dataclass
from typing import Any

from moka.domain.interfaces.Config import Config


@dataclass(frozen=True)
class ResolvedConfig(Config):
    """Effective configuration after applying all precedence layers."""

    data: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return dict(self.data)
