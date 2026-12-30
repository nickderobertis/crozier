

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_detected_language import (
    GoogleCloudDocumentaiV1DocumentPageDetectedLanguage,
)
from .google_cloud_documentai_v1document_page_layout import GoogleCloudDocumentaiV1DocumentPageLayout


class GoogleCloudDocumentaiV1DocumentPageVisualElement(UniversalBaseModel):
    """
    Detected non-text visual elements e.g. checkbox, signature etc. on the page.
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
    Layout for VisualElement.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of the VisualElement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
