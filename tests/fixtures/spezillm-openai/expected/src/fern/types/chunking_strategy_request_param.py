

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .static_chunking_strategy import StaticChunkingStrategy


class ChunkingStrategyRequestParam_Auto(UniversalBaseModel):
    """
    The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy.
    """

    type: typing.Literal["auto"] = "auto"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ChunkingStrategyRequestParam_Static(UniversalBaseModel):
    """
    The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy.
    """

    type: typing.Literal["static"] = "static"
    static: StaticChunkingStrategy

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ChunkingStrategyRequestParam = typing_extensions.Annotated[
    typing.Union[ChunkingStrategyRequestParam_Auto, ChunkingStrategyRequestParam_Static],
    pydantic.Field(discriminator="type"),
]
