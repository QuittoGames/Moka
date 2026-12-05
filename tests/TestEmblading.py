from dataclasses import dataclass, field

import numpy as np
from sentence_transformers import SentenceTransformer


@dataclass
class EmbeddingServiceMOCK:

    model: SentenceTransformer = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2",
            backend="onnx",
            model_kwargs={
                "provider": "DmlExecutionProvider"
            }
        )

    def encode(self, text: str) -> list[float]:
        result = self.model.encode(
            [text],
            convert_to_numpy=True
        )

        return result[0].tolist()

AI = EmbeddingServiceMOCK().encode("Cristo e Rei")
print(AI)
