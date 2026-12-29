

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_text_anchor_text_segment import (
    GoogleCloudDocumentaiV1DocumentTextAnchorTextSegment,
)


class GoogleCloudDocumentaiV1DocumentTextAnchor(UniversalBaseModel):
    """
    Text reference indexing into the Document.text.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Contains the content of the text span so that users do not have to look it up in the text_segments. It is always populated for formFields.
    """

    text_segments: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentTextAnchorTextSegment]],
        FieldMetadata(alias="textSegments"),
        pydantic.Field(alias="textSegments", description="The text segments from the Document.text."),
    ] = None
    """
    The text segments from the Document.text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
