

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_detected_language import (
    GoogleCloudDocumentaiV1DocumentPageDetectedLanguage,
)
from .google_cloud_documentai_v1document_page_layout import GoogleCloudDocumentaiV1DocumentPageLayout
from .google_cloud_documentai_v1document_page_token_detected_break import (
    GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreak,
)
from .google_cloud_documentai_v1document_page_token_style_info import GoogleCloudDocumentaiV1DocumentPageTokenStyleInfo
from .google_cloud_documentai_v1document_provenance import GoogleCloudDocumentaiV1DocumentProvenance


class GoogleCloudDocumentaiV1DocumentPageToken(UniversalBaseModel):
    """
    A detected token.
    """

    detected_break: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreak],
        FieldMetadata(alias="detectedBreak"),
        pydantic.Field(alias="detectedBreak", description="Detected break at the end of a Token."),
    ] = None
    """
    Detected break at the end of a Token.
    """

    detected_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageDetectedLanguage]],
        FieldMetadata(alias="detectedLanguages"),
        pydantic.Field(alias="detectedLanguages", description="A list of detected languages together with confidence."),
    ] = None
    """
    A list of detected languages together with confidence.
    """

    layout: typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayout] = pydantic.Field(default=None)
    """
    Layout for Token.
    """

    provenance: typing.Optional[GoogleCloudDocumentaiV1DocumentProvenance] = pydantic.Field(default=None)
    """
    The history of this annotation.
    """

    style_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageTokenStyleInfo],
        FieldMetadata(alias="styleInfo"),
        pydantic.Field(alias="styleInfo", description="Text style attributes."),
    ] = None
    """
    Text style attributes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
