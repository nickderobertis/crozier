

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpellResultSuggestionType(enum.StrEnum):
    """
    Suggestion triggered for the current query.
    """

    SUGGESTION_TYPE_UNSPECIFIED = "SUGGESTION_TYPE_UNSPECIFIED"
    NON_EMPTY_RESULTS_SPELL_SUGGESTION = "NON_EMPTY_RESULTS_SPELL_SUGGESTION"
    ZERO_RESULTS_FULL_PAGE_REPLACEMENT = "ZERO_RESULTS_FULL_PAGE_REPLACEMENT"

    def visit(
        self,
        suggestion_type_unspecified: typing.Callable[[], T_Result],
        non_empty_results_spell_suggestion: typing.Callable[[], T_Result],
        zero_results_full_page_replacement: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpellResultSuggestionType.SUGGESTION_TYPE_UNSPECIFIED:
            return suggestion_type_unspecified()
        if self is SpellResultSuggestionType.NON_EMPTY_RESULTS_SPELL_SUGGESTION:
            return non_empty_results_spell_suggestion()
        if self is SpellResultSuggestionType.ZERO_RESULTS_FULL_PAGE_REPLACEMENT:
            return zero_results_full_page_replacement()
