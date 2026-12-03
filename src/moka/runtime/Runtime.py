from ast import Global
from dataclasses import dataclass
from re import I

from moka.config.models.GlobalConfig import GlobalConfig
from moka.domain.interfaces.Config import Config

@dataclass
class Runtime:
    config:Config = GlobalConfig.load()
