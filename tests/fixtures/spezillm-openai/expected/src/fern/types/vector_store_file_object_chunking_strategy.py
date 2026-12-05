

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .static_chunking_strategy import StaticChunkingStrategy


class VectorStoreFileObjectChunkingStrategy_Static(UniversalBaseModel):
    """
    The strategy used to chunk the file.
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


class VectorStoreFileObjectChunkingStrategy_Other(UniversalBaseModel):
    """
    The strategy used to chunk the file.
    """

    type: typing.Literal["other"] = "other"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


VectorStoreFileObjectChunkingStrategy = typing_extensions.Annotated[
    typing.Union[VectorStoreFileObjectChunkingStrategy_Static, VectorStoreFileObjectChunkingStrategy_Other],
    pydantic.Field(discriminator="type"),
]
