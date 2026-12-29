

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auto_transform_config_mode import AutoTransformConfigMode


class AutoTransformConfig(UniversalBaseModel):
    mode: typing.Optional[AutoTransformConfigMode] = None
    chunk_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Chunk size for the transformation.
    """

    chunk_overlap: typing.Optional[int] = pydantic.Field(default=None)
    """
    Chunk overlap for the transformation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
