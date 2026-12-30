

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryCollectionScoreScoreType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    GENERAL = "GENERAL"

    def visit(self, unknown: typing.Callable[[], T_Result], general: typing.Callable[[], T_Result]) -> T_Result:
        if self is KnowledgeAnswersIntentQueryCollectionScoreScoreType.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryCollectionScoreScoreType.GENERAL:
            return general()
