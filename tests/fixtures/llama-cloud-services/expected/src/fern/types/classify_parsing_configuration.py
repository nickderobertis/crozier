

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .parser_languages import ParserLanguages


class ClassifyParsingConfiguration(UniversalBaseModel):
    """
    Parsing configuration for a classify job.
    """

    lang: typing.Optional[ParserLanguages] = pydantic.Field(default=None)
    """
    The language to parse the files in
    """

    max_pages: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of pages to parse
    """

    target_pages: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The pages to target for parsing (0-indexed, so first page is at 0)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
