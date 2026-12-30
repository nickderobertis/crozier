

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1document_page_block import GoogleCloudDocumentaiV1DocumentPageBlock
from .google_cloud_documentai_v1document_page_detected_barcode import GoogleCloudDocumentaiV1DocumentPageDetectedBarcode
from .google_cloud_documentai_v1document_page_detected_language import (
    GoogleCloudDocumentaiV1DocumentPageDetectedLanguage,
)
from .google_cloud_documentai_v1document_page_dimension import GoogleCloudDocumentaiV1DocumentPageDimension
from .google_cloud_documentai_v1document_page_form_field import GoogleCloudDocumentaiV1DocumentPageFormField
from .google_cloud_documentai_v1document_page_image import GoogleCloudDocumentaiV1DocumentPageImage
from .google_cloud_documentai_v1document_page_image_quality_scores import (
    GoogleCloudDocumentaiV1DocumentPageImageQualityScores,
)
from .google_cloud_documentai_v1document_page_layout import GoogleCloudDocumentaiV1DocumentPageLayout
from .google_cloud_documentai_v1document_page_line import GoogleCloudDocumentaiV1DocumentPageLine
from .google_cloud_documentai_v1document_page_matrix import GoogleCloudDocumentaiV1DocumentPageMatrix
from .google_cloud_documentai_v1document_page_paragraph import GoogleCloudDocumentaiV1DocumentPageParagraph
from .google_cloud_documentai_v1document_page_symbol import GoogleCloudDocumentaiV1DocumentPageSymbol
from .google_cloud_documentai_v1document_page_table import GoogleCloudDocumentaiV1DocumentPageTable
from .google_cloud_documentai_v1document_page_token import GoogleCloudDocumentaiV1DocumentPageToken
from .google_cloud_documentai_v1document_page_visual_element import GoogleCloudDocumentaiV1DocumentPageVisualElement
from .google_cloud_documentai_v1document_provenance import GoogleCloudDocumentaiV1DocumentProvenance


class GoogleCloudDocumentaiV1DocumentPage(UniversalBaseModel):
    """
    A page in a Document.
    """

    blocks: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageBlock]] = pydantic.Field(default=None)
    """
    A list of visually detected text blocks on the page. A block has a set of lines (collected into paragraphs) that have a common line-spacing and orientation.
    """

    detected_barcodes: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageDetectedBarcode]],
        FieldMetadata(alias="detectedBarcodes"),
        pydantic.Field(alias="detectedBarcodes", description="A list of detected barcodes."),
    ] = None
    """
    A list of detected barcodes.
    """

    detected_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageDetectedLanguage]],
        FieldMetadata(alias="detectedLanguages"),
        pydantic.Field(alias="detectedLanguages", description="A list of detected languages together with confidence."),
    ] = None
    """
    A list of detected languages together with confidence.
    """

    dimension: typing.Optional[GoogleCloudDocumentaiV1DocumentPageDimension] = pydantic.Field(default=None)
    """
    Physical dimension of the page.
    """

    form_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageFormField]],
        FieldMetadata(alias="formFields"),
        pydantic.Field(alias="formFields", description="A list of visually detected form fields on the page."),
    ] = None
    """
    A list of visually detected form fields on the page.
    """

    image: typing.Optional[GoogleCloudDocumentaiV1DocumentPageImage] = pydantic.Field(default=None)
    """
    Rendered image for this page. This image is preprocessed to remove any skew, rotation, and distortions such that the annotation bounding boxes can be upright and axis-aligned.
    """

    image_quality_scores: typing_extensions.Annotated[
        typing.Optional[GoogleCloudDocumentaiV1DocumentPageImageQualityScores],
        FieldMetadata(alias="imageQualityScores"),
        pydantic.Field(alias="imageQualityScores", description="Image quality scores."),
    ] = None
    """
    Image quality scores.
    """

    layout: typing.Optional[GoogleCloudDocumentaiV1DocumentPageLayout] = pydantic.Field(default=None)
    """
    Layout for the page.
    """

    lines: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageLine]] = pydantic.Field(default=None)
    """
    A list of visually detected text lines on the page. A collection of tokens that a human would perceive as a line.
    """

    page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageNumber"),
        pydantic.Field(
            alias="pageNumber",
            description="1-based index for current Page in a parent Document. Useful when a page is taken out of a Document for individual processing.",
        ),
    ] = None
    """
    1-based index for current Page in a parent Document. Useful when a page is taken out of a Document for individual processing.
    """

    paragraphs: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageParagraph]] = pydantic.Field(
        default=None
    )
    """
    A list of visually detected text paragraphs on the page. A collection of lines that a human would perceive as a paragraph.
    """

    provenance: typing.Optional[GoogleCloudDocumentaiV1DocumentProvenance] = pydantic.Field(default=None)
    """
    The history of this page.
    """

    symbols: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageSymbol]] = pydantic.Field(default=None)
    """
    A list of visually detected symbols on the page.
    """

    tables: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageTable]] = pydantic.Field(default=None)
    """
    A list of visually detected tables on the page.
    """

    tokens: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageToken]] = pydantic.Field(default=None)
    """
    A list of visually detected tokens on the page.
    """

    transforms: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageMatrix]] = pydantic.Field(default=None)
    """
    Transformation matrices that were applied to the original document image to produce Page.image.
    """

    visual_elements: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentPageVisualElement]],
        FieldMetadata(alias="visualElements"),
        pydantic.Field(
            alias="visualElements",
            description="A list of detected non-text visual elements e.g. checkbox, signature etc. on the page.",
        ),
    ] = None
    """
    A list of detected non-text visual elements e.g. checkbox, signature etc. on the page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
