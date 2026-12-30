

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chunking_mode import ChunkingMode


class Chunking(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    mode: typing.Optional[ChunkingMode] = None
    overlap_tokens: typing.Optional[int] = None
    size_tokens: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
