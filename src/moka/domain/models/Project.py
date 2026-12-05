from dataclasses import dataclass
from pathlib import Path
from re import I
from typing import List

from moka.domain.interfaces.Config import Config

@dataclass
class Project:
    name:str
    path: Path

    tasksPath:Path = Path(".moka/tasks.json")
