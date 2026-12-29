

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_embedded_images_options import LlamaParseEmbeddedImagesOptions
from .llama_parse_export_pdf_options import LlamaParseExportPdfOptions
from .llama_parse_markdown_options import LlamaParseMarkdownOptions
from .llama_parse_screenshots_options import LlamaParseScreenshotsOptions
from .llama_parse_spatial_text_options import LlamaParseSpatialTextOptions
from .llama_parse_tables_as_spreadsheet_options import LlamaParseTablesAsSpreadsheetOptions


class LlamaParseOutputOptions(UniversalBaseModel):
    markdown: typing.Optional[LlamaParseMarkdownOptions] = pydantic.Field(default=None)
    """
    Markdown output formatting options
    """

    spatial_text: typing.Optional[LlamaParseSpatialTextOptions] = pydantic.Field(default=None)
    """
    Spatial text output options
    """

    tables_as_spreadsheet: typing.Optional[LlamaParseTablesAsSpreadsheetOptions] = pydantic.Field(default=None)
    """
    Table export as spreadsheet options
    """

    embedded_images: typing.Optional[LlamaParseEmbeddedImagesOptions] = pydantic.Field(default=None)
    """
    Embedded image extraction options
    """

    screenshots: typing.Optional[LlamaParseScreenshotsOptions] = pydantic.Field(default=None)
    """
    Screenshot generation options
    """

    export_pdf: typing.Optional[LlamaParseExportPdfOptions] = pydantic.Field(default=None)
    """
    PDF export options
    """

    extract_printed_page_number: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Extract printed page numbers from the document
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
