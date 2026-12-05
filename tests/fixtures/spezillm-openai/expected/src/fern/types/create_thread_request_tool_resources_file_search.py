

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_thread_request_tool_resources_file_search_vector_stores_item import (
    CreateThreadRequestToolResourcesFileSearchVectorStoresItem,
)


class CreateThreadRequestToolResourcesFileSearch(UniversalBaseModel):
    vector_store_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The [vector store](/docs/api-reference/vector-stores/object) attached to this thread. There can be a maximum of 1 vector store attached to the thread.
    """

    vector_stores: typing.Optional[typing.List[CreateThreadRequestToolResourcesFileSearchVectorStoresItem]] = (
        pydantic.Field(default=None)
    )
    """
    A helper to create a [vector store](/docs/api-reference/vector-stores/object) with file_ids and attach it to this thread. There can be a maximum of 1 vector store attached to the thread.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
