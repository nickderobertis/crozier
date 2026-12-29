

import typing

from .config_compaction_max_context_one_value import ConfigCompactionMaxContextOneValue
from .config_compaction_max_context_zero import ConfigCompactionMaxContextZero

ConfigCompactionMaxContext = typing.Union[
    ConfigCompactionMaxContextZero, typing.Dict[str, ConfigCompactionMaxContextOneValue]
]
