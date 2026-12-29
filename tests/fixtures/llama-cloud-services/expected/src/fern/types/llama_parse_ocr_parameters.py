

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .parser_languages import ParserLanguages


class LlamaParseOcrParameters(UniversalBaseModel):
    languages: typing.Optional[typing.List[ParserLanguages]] = pydantic.Field(default=None)
    """
    List of languages to use for OCR processing
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
