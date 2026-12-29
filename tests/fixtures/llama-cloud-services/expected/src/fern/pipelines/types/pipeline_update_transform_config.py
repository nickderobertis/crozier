

import typing

from ...types.advanced_mode_transform_config import AdvancedModeTransformConfig
from ...types.auto_transform_config import AutoTransformConfig

PipelineUpdateTransformConfig = typing.Union[AutoTransformConfig, AdvancedModeTransformConfig]
