

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_anchor_page_ref import GoogleCloudDocumentaiV1DocumentPageAnchorPageRef


class GoogleCloudDocumentaiV1DocumentPageAnchor(UniversalBaseModel):
    """
    Referencing the visual context of the entity in the Document.pages. Page anchors can be cross-page, consist of multiple bounding polygons and optionally reference specific layout element types.
    """

    page_refs: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageAnchorPageRef]],
        FieldMetadata(alias="pageRefs"),
        pydantic.Field(alias="pageRefs", description="One or more references to visual page elements"),
    ] = None
    """
    One or more references to visual page elements
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
