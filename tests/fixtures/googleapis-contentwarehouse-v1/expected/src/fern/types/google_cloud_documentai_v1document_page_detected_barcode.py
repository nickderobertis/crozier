

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_documentai_v1barcode import GoogleCloudDocumentaiV1Barcode
from .google_cloud_documentai_v1document_page_layout import GoogleCloudDocumentaiV1DocumentPageLayout


class GoogleCloudDocumentaiV1DocumentPageDetectedBarcode(UniversalBaseModel):
    """
    A detected barcode.
    """

    barcode: typing.Optional[GoogleCloudDocumentaiV1Barcode] = pydantic.Field(default=None)
    """
    Detailed barcode information of the DetectedBarcode.
    """

    layout: typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayout] = pydantic.Field(default=None)
    """
    Layout for DetectedBarcode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
