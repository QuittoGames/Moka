from dataclasses import dataclass
from sentence_transformers import SentenceTransformer

from moka.domain.interfaces.Config import Config


@dataclass
class EmbeddingService:
    model: SentenceTransformer

    def encode(self, config: Config) -> str:
        raise NotImplementedError

    def setModel(self, config: Config) -> None:
        if config is None:
            raise
        self.model = SentenceTransformer(config.to_dict().get("model"))
