

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .science_citation import ScienceCitation


class ResearchScienceSearchScholarlyArticle(UniversalBaseModel):
    """
    Data and associated metadata for a scholarly pdf article.
    """

    citation: typing.Optional[ScienceCitation] = pydantic.Field(default=None)
    """
    Proto containing all of the Scholar Metadata for this article.
    """

    figure_or_table_image: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="figureOrTableImage"),
        pydantic.Field(
            alias="figureOrTableImage",
            description="contains the image of the figure or table cropped out of the pdf page encoded as a PNG.",
        ),
    ] = None
    """
    contains the image of the figure or table cropped out of the pdf page encoded as a PNG.
    """

    figure_or_table_ocr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="figureOrTableOcrText"),
        pydantic.Field(
            alias="figureOrTableOcrText",
            description="Contains the text (as detected by OCR) contained inside the image of the figure or table.",
        ),
    ] = None
    """
    Contains the text (as detected by OCR) contained inside the image of the figure or table.
    """

    landing_page_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="landingPageUrl"),
        pydantic.Field(alias="landingPageUrl", description="The url of the landing page for the scholarly article."),
    ] = None
    """
    The url of the landing page for the scholarly article.
    """

    page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageNumber"),
        pydantic.Field(
            alias="pageNumber",
            description="The page number where the table and figure is located in the original pdf document.",
        ),
    ] = None
    """
    The page number where the table and figure is located in the original pdf document.
    """

    pdf_download_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pdfDownloadUrl"),
        pydantic.Field(
            alias="pdfDownloadUrl", description="The url where the pdf file is located for the scholarly article."
        ),
    ] = None
    """
    The url where the pdf file is located for the scholarly article.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
