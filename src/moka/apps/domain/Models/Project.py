from dataclasses import dataclass
from pathlib import Path
from typing import List

@dataclass
class Project:
    name:str
    path: Path
    categorys: List[str]
