

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk_custom_metadata import GroundingChunkCustomMetadata
from .rag_chunk import RagChunk


class GroundingChunkRetrievedContext(UniversalBaseModel):
    """
    Context retrieved from a data source to ground the model's response.

    This is used when a retrieval tool fetches information from a user-provided
    corpus or a public dataset.
    """

    document_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentName"),
        pydantic.Field(
            alias="documentName",
            description="Output only. The full resource name of the referenced Vertex AI Search document. This is used to identify the specific document that was retrieved. The format is `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Output only. The full resource name of the referenced Vertex AI Search document. This is used to identify the specific document that was retrieved. The format is `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. This field is not supported in Gemini API.
    """

    rag_chunk: typing_extensions.Annotated[
        typing.Optional[RagChunk],
        FieldMetadata(alias="ragChunk"),
        pydantic.Field(
            alias="ragChunk",
            description="Additional context for a Retrieval-Augmented Generation (RAG) retrieval result. This is populated only when the RAG retrieval tool is used. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Additional context for a Retrieval-Augmented Generation (RAG) retrieval result. This is populated only when the RAG retrieval tool is used. This field is not supported in Gemini API.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content of the retrieved data source.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the retrieved data source.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URI of the retrieved data source.
    """

    custom_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[GroundingChunkCustomMetadata]],
        FieldMetadata(alias="customMetadata"),
        pydantic.Field(
            alias="customMetadata",
            description="Optional. User-provided metadata about the retrieved context. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. User-provided metadata about the retrieved context. This field is not supported in Vertex AI.
    """

    file_search_store: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileSearchStore"),
        pydantic.Field(
            alias="fileSearchStore",
            description="Optional. Name of the `FileSearchStore` containing the document. Example: `fileSearchStores/123`. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. Name of the `FileSearchStore` containing the document. Example: `fileSearchStores/123`. This field is not supported in Vertex AI.
    """

    page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageNumber"),
        pydantic.Field(
            alias="pageNumber",
            description="Optional. Page number of the retrieved context, if applicable. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. Page number of the retrieved context, if applicable. This field is not supported in Vertex AI.
    """

    media_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaId"),
        pydantic.Field(
            alias="mediaId",
            description="Optional. The media blob resource name for multimodal file search results. Format: fileSearchStores/{file_search_store_id}/media/{blob_id}. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. The media blob resource name for multimodal file search results. Format: fileSearchStores/{file_search_store_id}/media/{blob_id}. This field is not supported in Vertex AI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
