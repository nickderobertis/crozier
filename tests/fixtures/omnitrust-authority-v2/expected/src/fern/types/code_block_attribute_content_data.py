

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .programming_language_enum import ProgrammingLanguageEnum


class CodeBlockAttributeContentData(UniversalBaseModel):
    language: ProgrammingLanguageEnum = pydantic.Field()
    """
    Definition of programming languages used for code
    """

    code: str = pydantic.Field()
    """
    Block of the code in Base64. Formatting of the code is specified by variable language
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
