

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryTokenSynonymSource(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    SQUERY = "SQUERY"

    def visit(self, unknown: typing.Callable[[], T_Result], squery: typing.Callable[[], T_Result]) -> T_Result:
        if self is KnowledgeAnswersIntentQueryTokenSynonymSource.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryTokenSynonymSource.SQUERY:
            return squery()
