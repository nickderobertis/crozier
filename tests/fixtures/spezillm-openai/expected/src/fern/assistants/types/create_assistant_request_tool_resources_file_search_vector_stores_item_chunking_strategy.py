

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy_static_static import (
    CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic,
)


class CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto(UniversalBaseModel):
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


class CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static(UniversalBaseModel):
    """
    The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy.
    """

    type: typing.Literal["static"] = "static"
    static: CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategyStaticStatic

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy = typing_extensions.Annotated[
    typing.Union[
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Auto,
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy_Static,
    ],
    pydantic.Field(discriminator="type"),
]
