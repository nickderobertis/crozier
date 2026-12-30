

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_entity_normalized_value import (
    GoogleCloudDocumentaiV1DocumentEntityNormalizedValue,
)
from .google_cloud_documentai_v1document_page_anchor import GoogleCloudDocumentaiV1DocumentPageAnchor
from .google_cloud_documentai_v1document_provenance import GoogleCloudDocumentaiV1DocumentProvenance
from .google_cloud_documentai_v1document_text_anchor import GoogleCloudDocumentaiV1DocumentTextAnchor


class GoogleCloudDocumentaiV1DocumentEntity(UniversalBaseModel):
    """
    An entity that could be a phrase in the text or a property that belongs to the document. It is a known entity type, such as a person, an organization, or location.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional. Confidence of detected Schema entity. Range `[0, 1]`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Canonical id. This will be a unique value in the entity list for this document.
    """

    mention_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mentionId"),
        pydantic.Field(alias="mentionId", description="Optional. Deprecated. Use `id` field instead."),
    ] = None
    """
    Optional. Deprecated. Use `id` field instead.
    """

    mention_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mentionText"),
        pydantic.Field(
            alias="mentionText", description="Optional. Text value of the entity e.g. `1600 Amphitheatre Pkwy`."
        ),
    ] = None
    """
    Optional. Text value of the entity e.g. `1600 Amphitheatre Pkwy`.
    """

    normalized_value: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentEntityNormalizedValue],
        FieldMetadata(alias="normalizedValue"),
        pydantic.Field(
            alias="normalizedValue",
            description="Optional. Normalized entity value. Absent if the extracted value could not be converted or the type (e.g. address) is not supported for certain parsers. This field is also only populated for certain supported document types.",
        ),
    ] = None
    """
    Optional. Normalized entity value. Absent if the extracted value could not be converted or the type (e.g. address) is not supported for certain parsers. This field is also only populated for certain supported document types.
    """

    page_anchor: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageAnchor],
        FieldMetadata(alias="pageAnchor"),
        pydantic.Field(
            alias="pageAnchor",
            description="Optional. Represents the provenance of this entity wrt. the location on the page where it was found.",
        ),
    ] = None
    """
    Optional. Represents the provenance of this entity wrt. the location on the page where it was found.
    """

    properties: typing.Optional[typing.List["GoogleCloudDocumentaiV1DocumentEntity"]] = pydantic.Field(default=None)
    """
    Optional. Entities can be nested to form a hierarchical data structure representing the content in the document.
    """

    provenance: typing.Optional[GoogleCloudDocumentaiV1DocumentProvenance] = pydantic.Field(default=None)
    """
    Optional. The history of this annotation.
    """

    redacted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional. Whether the entity will be redacted for de-identification purposes.
    """

    text_anchor: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentTextAnchor],
        FieldMetadata(alias="textAnchor"),
        pydantic.Field(
            alias="textAnchor",
            description="Optional. Provenance of the entity. Text anchor indexing into the Document.text.",
        ),
    ] = None
    """
    Optional. Provenance of the entity. Text anchor indexing into the Document.text.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. Entity type from a schema e.g. `Address`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudDocumentaiV1DocumentEntity)
