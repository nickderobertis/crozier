

import typing

from .advanced_mode_transform_config import AdvancedModeTransformConfig
from .auto_transform_config import AutoTransformConfig

PipelineCreateTransformConfig = typing.Union[AutoTransformConfig, AdvancedModeTransformConfig]
