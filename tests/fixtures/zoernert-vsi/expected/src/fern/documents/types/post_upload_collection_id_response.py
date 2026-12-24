

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .post_upload_collection_id_response_document import PostUploadCollectionIdResponseDocument


class PostUploadCollectionIdResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    message: typing.Optional[str] = None
    document: typing.Optional[PostUploadCollectionIdResponseDocument] = None
    chunks_stored: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="chunksStored"), pydantic.Field(alias="chunksStored")
    ] = None
    total_chunks: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalChunks"), pydantic.Field(alias="totalChunks")
    ] = None
    processing_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="processingTime"), pydantic.Field(alias="processingTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
