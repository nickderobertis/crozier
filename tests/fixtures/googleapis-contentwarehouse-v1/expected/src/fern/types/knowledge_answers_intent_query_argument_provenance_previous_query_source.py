

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    QUERY_STRING = "QUERY_STRING"
    INTERPRETATION = "INTERPRETATION"
    QUERY_JOIN = "QUERY_JOIN"
    PROMPT = "PROMPT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        query_string: typing.Callable[[], T_Result],
        interpretation: typing.Callable[[], T_Result],
        query_join: typing.Callable[[], T_Result],
        prompt: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource.QUERY_STRING:
            return query_string()
        if self is KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource.INTERPRETATION:
            return interpretation()
        if self is KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource.QUERY_JOIN:
            return query_join()
        if self is KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource.PROMPT:
            return prompt()
