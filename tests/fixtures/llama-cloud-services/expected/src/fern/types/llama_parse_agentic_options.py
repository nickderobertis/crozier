

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_ignore_options import LlamaParseIgnoreOptions
from .llama_parse_ocr_parameters import LlamaParseOcrParameters


class LlamaParseAgenticOptions(UniversalBaseModel):
    """
    Options for agentic tier parsing (with AI agents).
    """

    ignore: typing.Optional[LlamaParseIgnoreOptions] = pydantic.Field(default=None)
    """
    Options for ignoring specific text types
    """

    ocr_parameters: typing.Optional[LlamaParseOcrParameters] = pydantic.Field(default=None)
    """
    OCR configuration parameters
    """

    aggressive_table_extraction: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to use aggressive table extraction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
