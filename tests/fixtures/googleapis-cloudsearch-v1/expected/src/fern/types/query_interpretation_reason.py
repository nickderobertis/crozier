

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryInterpretationReason(enum.StrEnum):
    """
    The reason for interpretation of the query. This field will not be UNSPECIFIED if the interpretation type is not NONE.
    """

    UNSPECIFIED = "UNSPECIFIED"
    QUERY_HAS_NATURAL_LANGUAGE_INTENT = "QUERY_HAS_NATURAL_LANGUAGE_INTENT"
    NOT_ENOUGH_RESULTS_FOUND_FOR_USER_QUERY = "NOT_ENOUGH_RESULTS_FOUND_FOR_USER_QUERY"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        query_has_natural_language_intent: typing.Callable[[], T_Result],
        not_enough_results_found_for_user_query: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QueryInterpretationReason.UNSPECIFIED:
            return unspecified()
        if self is QueryInterpretationReason.QUERY_HAS_NATURAL_LANGUAGE_INTENT:
            return query_has_natural_language_intent()
        if self is QueryInterpretationReason.NOT_ENOUGH_RESULTS_FOUND_FOR_USER_QUERY:
            return not_enough_results_found_for_user_query()
