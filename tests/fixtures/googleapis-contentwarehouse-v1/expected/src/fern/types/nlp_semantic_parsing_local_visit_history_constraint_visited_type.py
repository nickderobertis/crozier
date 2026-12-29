

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalVisitHistoryConstraintVisitedType(enum.StrEnum):
    UNKNOWN_VISITED_TYPE = "UNKNOWN_VISITED_TYPE"
    VISITED = "VISITED"
    NOT_VISITED = "NOT_VISITED"

    def visit(
        self,
        unknown_visited_type: typing.Callable[[], T_Result],
        visited: typing.Callable[[], T_Result],
        not_visited: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalVisitHistoryConstraintVisitedType.UNKNOWN_VISITED_TYPE:
            return unknown_visited_type()
        if self is NlpSemanticParsingLocalVisitHistoryConstraintVisitedType.VISITED:
            return visited()
        if self is NlpSemanticParsingLocalVisitHistoryConstraintVisitedType.NOT_VISITED:
            return not_visited()
