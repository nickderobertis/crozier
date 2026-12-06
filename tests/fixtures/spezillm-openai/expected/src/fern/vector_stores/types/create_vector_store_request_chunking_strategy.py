

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.static_chunking_strategy import StaticChunkingStrategy


class CreateVectorStoreRequestChunkingStrategy_Auto(UniversalBaseModel):
    """
    The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.
    """

    type: typing.Literal["auto"] = "auto"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateVectorStoreRequestChunkingStrategy_Static(UniversalBaseModel):
    """
    The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.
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


CreateVectorStoreRequestChunkingStrategy = typing_extensions.Annotated[
    typing.Union[CreateVectorStoreRequestChunkingStrategy_Auto, CreateVectorStoreRequestChunkingStrategy_Static],
    pydantic.Field(discriminator="type"),
]
