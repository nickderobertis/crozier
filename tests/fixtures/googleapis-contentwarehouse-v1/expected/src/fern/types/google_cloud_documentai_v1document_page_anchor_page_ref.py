

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1bounding_poly import GoogleCloudDocumentaiV1BoundingPoly
from .google_cloud_documentai_v1document_page_anchor_page_ref_layout_type import (
    GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType,
)


class GoogleCloudDocumentaiV1DocumentPageAnchorPageRef(UniversalBaseModel):
    """
    Represents a weak reference to a page element within a document.
    """

    bounding_poly: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1BoundingPoly],
        FieldMetadata(alias="boundingPoly"),
        pydantic.Field(
            alias="boundingPoly",
            description="Optional. Identifies the bounding polygon of a layout element on the page.",
        ),
    ] = None
    """
    Optional. Identifies the bounding polygon of a layout element on the page.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional. Confidence of detected page element, if applicable. Range `[0, 1]`.
    """

    layout_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="layoutId"),
        pydantic.Field(alias="layoutId", description="Optional. Deprecated. Use PageRef.bounding_poly instead."),
    ] = None
    """
    Optional. Deprecated. Use PageRef.bounding_poly instead.
    """

    layout_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType],
        FieldMetadata(alias="layoutType"),
        pydantic.Field(
            alias="layoutType", description="Optional. The type of the layout element that is being referenced if any."
        ),
    ] = None
    """
    Optional. The type of the layout element that is being referenced if any.
    """

    page: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. Index into the Document.pages element, for example using `Document.pages` to locate the related page element. This field is skipped when its value is the default `0`. See https://developers.google.com/protocol-buffers/docs/proto3#json.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
