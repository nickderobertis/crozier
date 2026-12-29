

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .advanced_mode_transform_config_chunking_config import AdvancedModeTransformConfigChunkingConfig
from .advanced_mode_transform_config_mode import AdvancedModeTransformConfigMode
from .advanced_mode_transform_config_segmentation_config import AdvancedModeTransformConfigSegmentationConfig


class AdvancedModeTransformConfig(UniversalBaseModel):
    mode: typing.Optional[AdvancedModeTransformConfigMode] = None
    segmentation_config: typing.Optional[AdvancedModeTransformConfigSegmentationConfig] = pydantic.Field(default=None)
    """
    Configuration for the segmentation.
    """

    chunking_config: typing.Optional[AdvancedModeTransformConfigChunkingConfig] = pydantic.Field(default=None)
    """
    Configuration for the chunking.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
