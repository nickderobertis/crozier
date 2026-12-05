

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.metadata import Metadata
from .create_assistant_request_tool_resources_file_search_vector_stores_item_chunking_strategy import (
    CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy,
)


class CreateAssistantRequestToolResourcesFileSearchVectorStoresItem(UniversalBaseModel):
    file_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of [file](/docs/api-reference/files) IDs to add to the vector store. There can be a maximum of 10000 files in a vector store.
    """

    chunking_strategy: typing.Optional[
        CreateAssistantRequestToolResourcesFileSearchVectorStoresItemChunkingStrategy
    ] = pydantic.Field(default=None)
    """
    The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy.
    """

    metadata: typing.Optional[Metadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
