from dataclasses import dataclass
from pathlib import Path
from re import I
from typing import List

from moka.core.domain.Interfaces.Config import Config

@dataclass
class Project:
    name:str
    path: Path
    categorys: List[str]

    localConfig: Config
