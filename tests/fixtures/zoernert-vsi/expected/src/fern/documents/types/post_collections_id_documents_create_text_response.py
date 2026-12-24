

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.document import Document
from .post_collections_id_documents_create_text_response_processing_method import (
    PostCollectionsIdDocumentsCreateTextResponseProcessingMethod,
)


class PostCollectionsIdDocumentsCreateTextResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    message: typing.Optional[str] = None
    document: typing.Optional[Document] = None
    collection: typing.Optional[str] = None
    chunks_stored: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="chunksStored"), pydantic.Field(alias="chunksStored")
    ] = None
    chunks_skipped: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="chunksSkipped"), pydantic.Field(alias="chunksSkipped")
    ] = None
    total_chunks: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalChunks"), pydantic.Field(alias="totalChunks")
    ] = None
    processing_method: typing_extensions.Annotated[
        typing.Optional[PostCollectionsIdDocumentsCreateTextResponseProcessingMethod],
        FieldMetadata(alias="processingMethod"),
        pydantic.Field(alias="processingMethod"),
    ] = None
    content_length: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="contentLength"), pydantic.Field(alias="contentLength")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
