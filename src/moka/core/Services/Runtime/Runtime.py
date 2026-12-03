from ast import Global
from dataclasses import dataclass
from re import I

from moka.core.Config.GlobalConfig import GlobalConfig
from moka.core.domain.Interfaces.Config import Config

@dataclass
class Runtime:
    config:Config = GlobalConfig.load()
