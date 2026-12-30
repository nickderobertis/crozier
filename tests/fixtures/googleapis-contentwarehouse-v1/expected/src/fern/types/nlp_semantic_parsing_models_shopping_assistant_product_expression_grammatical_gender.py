

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalGender(enum.StrEnum):
    UNKNOWN_GENDER = "UNKNOWN_GENDER"
    FEMININE = "FEMININE"
    MASCULINE = "MASCULINE"

    def visit(
        self,
        unknown_gender: typing.Callable[[], T_Result],
        feminine: typing.Callable[[], T_Result],
        masculine: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalGender.UNKNOWN_GENDER:
            return unknown_gender()
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalGender.FEMININE:
            return feminine()
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalGender.MASCULINE:
            return masculine()
