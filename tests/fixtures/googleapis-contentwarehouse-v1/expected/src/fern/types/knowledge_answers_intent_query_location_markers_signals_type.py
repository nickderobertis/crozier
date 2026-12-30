

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryLocationMarkersSignalsType(enum.StrEnum):
    """
    The type of the lightweight token match.
    """

    UNKNOWN = "UNKNOWN"
    SOURCE = "SOURCE"
    GOAL = "GOAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        source: typing.Callable[[], T_Result],
        goal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryLocationMarkersSignalsType.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryLocationMarkersSignalsType.SOURCE:
            return source()
        if self is KnowledgeAnswersIntentQueryLocationMarkersSignalsType.GOAL:
            return goal()
