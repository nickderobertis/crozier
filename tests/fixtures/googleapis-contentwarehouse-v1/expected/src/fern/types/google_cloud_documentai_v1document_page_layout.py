

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1bounding_poly import GoogleCloudDocumentaiV1BoundingPoly
from .google_cloud_documentai_v1document_page_layout_orientation import (
    GoogleCloudDocumentaiV1DocumentPageLayoutOrientation,
)
from .google_cloud_documentai_v1document_text_anchor import GoogleCloudDocumentaiV1DocumentTextAnchor


class GoogleCloudDocumentaiV1DocumentPageLayout(UniversalBaseModel):
    """
    Visual element describing a layout unit on a page.
    """

    bounding_poly: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1BoundingPoly],
        FieldMetadata(alias="boundingPoly"),
        pydantic.Field(alias="boundingPoly", description="The bounding polygon for the Layout."),
    ] = None
    """
    The bounding polygon for the Layout.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence of the current Layout within context of the object this layout is for. e.g. confidence can be for a single token, a table, a visual element, etc. depending on context. Range `[0, 1]`.
    """

    orientation: typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayoutOrientation] = pydantic.Field(default=None)
    """
    Detected orientation for the Layout.
    """

    text_anchor: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentTextAnchor],
        FieldMetadata(alias="textAnchor"),
        pydantic.Field(alias="textAnchor", description="Text anchor indexing into the Document.text."),
    ] = None
    """
    Text anchor indexing into the Document.text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
