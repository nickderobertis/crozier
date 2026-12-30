

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryFunctionCallSignalsIntentAnnotationSourcesItem(enum.StrEnum):
    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    ORBIT = "ORBIT"
    LEXICON = "LEXICON"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        orbit: typing.Callable[[], T_Result],
        lexicon: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsIntentAnnotationSourcesItem.UNKNOWN_SOURCE:
            return unknown_source()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsIntentAnnotationSourcesItem.ORBIT:
            return orbit()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsIntentAnnotationSourcesItem.LEXICON:
            return lexicon()
