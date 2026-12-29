

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_html_options import LlamaParseHtmlOptions
from .llama_parse_pdf_options import LlamaParsePdfOptions
from .llama_parse_presentation_options import LlamaParsePresentationOptions
from .llama_parse_spreadsheet_options import LlamaParseSpreadsheetOptions


class LlamaParseInputOptions(UniversalBaseModel):
    html: typing.Optional[LlamaParseHtmlOptions] = pydantic.Field(default=None)
    """
    HTML-specific parsing options
    """

    pdf: typing.Optional[LlamaParsePdfOptions] = pydantic.Field(default=None)
    """
    PDF-specific parsing options
    """

    spreadsheet: typing.Optional[LlamaParseSpreadsheetOptions] = pydantic.Field(default=None)
    """
    Spreadsheet-specific parsing options
    """

    presentation: typing.Optional[LlamaParsePresentationOptions] = pydantic.Field(default=None)
    """
    Presentation-specific parsing options
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
