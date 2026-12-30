

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber(enum.StrEnum):
    UNKNOWN_NUMBER = "UNKNOWN_NUMBER"
    PLURAL = "PLURAL"
    SINGULAR = "SINGULAR"
    DUAL = "DUAL"

    def visit(
        self,
        unknown_number: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
        singular: typing.Callable[[], T_Result],
        dual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber.UNKNOWN_NUMBER:
            return unknown_number()
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber.PLURAL:
            return plural()
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber.SINGULAR:
            return singular()
        if self is NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber.DUAL:
            return dual()
