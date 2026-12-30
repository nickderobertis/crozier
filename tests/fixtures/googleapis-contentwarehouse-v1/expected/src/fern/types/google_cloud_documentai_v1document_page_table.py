

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_detected_language import (
    GoogleCloudDocumentaiV1DocumentPageDetectedLanguage,
)
from .google_cloud_documentai_v1document_page_layout import GoogleCloudDocumentaiV1DocumentPageLayout
from .google_cloud_documentai_v1document_page_table_table_row import GoogleCloudDocumentaiV1DocumentPageTableTableRow
from .google_cloud_documentai_v1document_provenance import GoogleCloudDocumentaiV1DocumentProvenance


class GoogleCloudDocumentaiV1DocumentPageTable(UniversalBaseModel):
    """
    A table representation similar to HTML table structure.
    """

    body_rows: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageTableTableRow]],
        FieldMetadata(alias="bodyRows"),
        pydantic.Field(alias="bodyRows", description="Body rows of the table."),
    ] = None
    """
    Body rows of the table.
    """

    detected_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageDetectedLanguage]],
        FieldMetadata(alias="detectedLanguages"),
        pydantic.Field(alias="detectedLanguages", description="A list of detected languages together with confidence."),
    ] = None
    """
    A list of detected languages together with confidence.
    """

    header_rows: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageTableTableRow]],
        FieldMetadata(alias="headerRows"),
        pydantic.Field(alias="headerRows", description="Header rows of the table."),
    ] = None
    """
    Header rows of the table.
    """

    layout: typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayout] = pydantic.Field(default=None)
    """
    Layout for Table.
    """

    provenance: typing.Optional[GoogleCloudDocumentaiV1DocumentProvenance] = pydantic.Field(default=None)
    """
    The history of this table.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
