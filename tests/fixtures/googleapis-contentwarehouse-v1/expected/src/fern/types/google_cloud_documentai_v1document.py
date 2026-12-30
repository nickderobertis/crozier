

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_entity_relation import GoogleCloudDocumentaiV1DocumentEntityRelation
from .google_cloud_documentai_v1document_page import GoogleCloudDocumentaiV1DocumentPage
from .google_cloud_documentai_v1document_revision import GoogleCloudDocumentaiV1DocumentRevision
from .google_cloud_documentai_v1document_shard_info import GoogleCloudDocumentaiV1DocumentShardInfo
from .google_cloud_documentai_v1document_style import GoogleCloudDocumentaiV1DocumentStyle
from .google_cloud_documentai_v1document_text_change import GoogleCloudDocumentaiV1DocumentTextChange
from .google_rpc_status import GoogleRpcStatus


class GoogleCloudDocumentaiV1Document(UniversalBaseModel):
    """
    Document represents the canonical document resource in Document AI. It is an interchange format that provides insights into documents and allows for collaboration between users and Document AI to iterate and optimize for quality.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Inline document content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64.
    """

    entities: typing.Optional[typing.List["GoogleCloudDocumentaiV1DocumentEntity"]] = pydantic.Field(default=None)
    """
    A list of entities detected on Document.text. For document shards, entities in this list may cross shard boundaries.
    """

    entity_relations: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentEntityRelation]],
        FieldMetadata(alias="entityRelations"),
        pydantic.Field(alias="entityRelations", description="Placeholder. Relationship among Document.entities."),
    ] = None
    """
    Placeholder. Relationship among Document.entities.
    """

    error: typing.Optional[GoogleRpcStatus] = pydantic.Field(default=None)
    """
    Any error that occurred while processing this document.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType",
            description="An IANA published [media type (MIME type)](https://www.iana.org/assignments/media-types/media-types.xhtml).",
        ),
    ] = None
    """
    An IANA published [media type (MIME type)](https://www.iana.org/assignments/media-types/media-types.xhtml).
    """

    pages: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPage]] = pydantic.Field(default=None)
    """
    Visual page layout for the Document.
    """

    revisions: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentRevision]] = pydantic.Field(default=None)
    """
    Placeholder. Revision history of this document.
    """

    shard_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentShardInfo],
        FieldMetadata(alias="shardInfo"),
        pydantic.Field(
            alias="shardInfo",
            description="Information about the sharding if this document is sharded part of a larger document. If the document is not sharded, this message is not specified.",
        ),
    ] = None
    """
    Information about the sharding if this document is sharded part of a larger document. If the document is not sharded, this message is not specified.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. UTF-8 encoded text in reading order from the document.
    """

    text_changes: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentTextChange]],
        FieldMetadata(alias="textChanges"),
        pydantic.Field(
            alias="textChanges",
            description="Placeholder. A list of text corrections made to Document.text. This is usually used for annotating corrections to OCR mistakes. Text changes for a given revision may not overlap with each other.",
        ),
    ] = None
    """
    Placeholder. A list of text corrections made to Document.text. This is usually used for annotating corrections to OCR mistakes. Text changes for a given revision may not overlap with each other.
    """

    text_styles: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentStyle]],
        FieldMetadata(alias="textStyles"),
        pydantic.Field(alias="textStyles", description="Styles for the Document.text."),
    ] = None
    """
    Styles for the Document.text.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Currently supports Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. For more information, refer to [Google Cloud Storage Request URIs](https://cloud.google.com/storage/docs/reference-uris).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_documentai_v1document_entity import GoogleCloudDocumentaiV1DocumentEntity

update_forward_refs(
    GoogleCloudDocumentaiV1Document, GoogleCloudDocumentaiV1DocumentEntity=GoogleCloudDocumentaiV1DocumentEntity
)
