

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_collections_collection_id_snippets_chunk_id_response_data import (
    GetCollectionsCollectionIdSnippetsChunkIdResponseData,
)


class GetCollectionsCollectionIdSnippetsChunkIdResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[GetCollectionsCollectionIdSnippetsChunkIdResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
