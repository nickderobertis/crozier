

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetCollectionsCollectionIdSnippetsChunkIdResponseData(UniversalBaseModel):
    content: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    chunk_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="chunkIndex"), pydantic.Field(alias="chunkIndex")
    ] = None
    collection_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="collectionName"), pydantic.Field(alias="collectionName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
