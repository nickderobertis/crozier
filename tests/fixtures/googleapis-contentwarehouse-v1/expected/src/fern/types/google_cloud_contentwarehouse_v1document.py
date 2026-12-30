

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document_content_category import (
    GoogleCloudContentwarehouseV1DocumentContentCategory,
)
from .google_cloud_contentwarehouse_v1document_raw_document_file_type import (
    GoogleCloudContentwarehouseV1DocumentRawDocumentFileType,
)
from .google_cloud_documentai_v1document import GoogleCloudDocumentaiV1Document


class GoogleCloudContentwarehouseV1Document(UniversalBaseModel):
    """
    Defines the structure for content warehouse document proto.
    """

    cloud_ai_document: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1Document],
        FieldMetadata(alias="cloudAiDocument"),
        pydantic.Field(
            alias="cloudAiDocument", description="Document AI format to save the structured content, including OCR."
        ),
    ] = None
    """
    Document AI format to save the structured content, including OCR.
    """

    content_category: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DocumentContentCategory],
        FieldMetadata(alias="contentCategory"),
        pydantic.Field(
            alias="contentCategory",
            description="Indicates the category (image, audio, video etc.) of the original content.",
        ),
    ] = None
    """
    Indicates the category (image, audio, video etc.) of the original content.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. The time when the document is created."),
    ] = None
    """
    Output only. The time when the document is created.
    """

    creator: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user who creates the document.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="Required. Display name of the document given by the user. This name will be displayed in the UI. Customer can populate this field with the name of the document. This differs from the 'title' field as 'title' is optional and stores the top heading in the document.",
        ),
    ] = None
    """
    Required. Display name of the document given by the user. This name will be displayed in the UI. Customer can populate this field with the name of the document. This differs from the 'title' field as 'title' is optional and stores the top heading in the document.
    """

    display_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayUri"),
        pydantic.Field(alias="displayUri", description="Uri to display the document, for example, in the UI."),
    ] = None
    """
    Uri to display the document, for example, in the UI.
    """

    disposition_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dispositionTime"),
        pydantic.Field(
            alias="dispositionTime",
            description="Output only. If linked to a Collection with RetentionPolicy, the date when the document becomes mutable.",
        ),
    ] = None
    """
    Output only. If linked to a Collection with RetentionPolicy, the date when the document becomes mutable.
    """

    document_schema_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentSchemaName"),
        pydantic.Field(
            alias="documentSchemaName",
            description="The Document schema name. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.",
        ),
    ] = None
    """
    The Document schema name. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.
    """

    inline_raw_document: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inlineRawDocument"),
        pydantic.Field(alias="inlineRawDocument", description="Raw document content."),
    ] = None
    """
    Raw document content.
    """

    legal_hold: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="legalHold"),
        pydantic.Field(alias="legalHold", description="Output only. Indicates if the document has a legal hold on it."),
    ] = None
    """
    Output only. Indicates if the document has a legal hold on it.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The resource name of the document. Format: projects/{project_number}/locations/{location}/documents/{document_id}. The name is ignored when creating a document.
    """

    plain_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="plainText"),
        pydantic.Field(alias="plainText", description="Other document format, such as PPTX, XLXS"),
    ] = None
    """
    Other document format, such as PPTX, XLXS
    """

    properties: typing.Optional[typing.List["GoogleCloudContentwarehouseV1Property"]] = pydantic.Field(default=None)
    """
    List of values that are user supplied metadata.
    """

    raw_document_file_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1DocumentRawDocumentFileType],
        FieldMetadata(alias="rawDocumentFileType"),
        pydantic.Field(
            alias="rawDocumentFileType",
            description="This is used when DocAI was not used to load the document and parsing/ extracting is needed for the inline_raw_document. For example, if inline_raw_document is the byte representation of a PDF file, then this should be set to: RAW_DOCUMENT_FILE_TYPE_PDF.",
        ),
    ] = None
    """
    This is used when DocAI was not used to load the document and parsing/ extracting is needed for the inline_raw_document. For example, if inline_raw_document is the byte representation of a PDF file, then this should be set to: RAW_DOCUMENT_FILE_TYPE_PDF.
    """

    raw_document_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawDocumentPath"),
        pydantic.Field(alias="rawDocumentPath", description="Raw document file in Cloud Storage path."),
    ] = None
    """
    Raw document file in Cloud Storage path.
    """

    reference_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="referenceId"),
        pydantic.Field(
            alias="referenceId",
            description="The reference ID set by customers. Must be unique per project and location.",
        ),
    ] = None
    """
    The reference ID set by customers. Must be unique per project and location.
    """

    text_extraction_disabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="textExtractionDisabled"),
        pydantic.Field(alias="textExtractionDisabled", description="If true, text extraction will not be performed."),
    ] = None
    """
    If true, text extraction will not be performed.
    """

    text_extraction_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="textExtractionEnabled"),
        pydantic.Field(alias="textExtractionEnabled", description="If true, text extraction will be performed."),
    ] = None
    """
    If true, text extraction will be performed.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title that describes the document. This can be the top heading or text that describes the document.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(alias="updateTime", description="Output only. The time when the document is last updated."),
    ] = None
    """
    Output only. The time when the document is last updated.
    """

    updater: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user who lastly updates the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_contentwarehouse_v1property import GoogleCloudContentwarehouseV1Property
from .google_cloud_contentwarehouse_v1property_array import GoogleCloudContentwarehouseV1PropertyArray

update_forward_refs(
    GoogleCloudContentwarehouseV1Document,
    GoogleCloudContentwarehouseV1Property=GoogleCloudContentwarehouseV1Property,
    GoogleCloudContentwarehouseV1PropertyArray=GoogleCloudContentwarehouseV1PropertyArray,
)
