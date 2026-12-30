

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefPerDocRelevanceRatingContentRelevant(enum.StrEnum):
    NONE = "NONE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    NOT_RELEVANT = "NOT_RELEVANT"
    BARELY_RELEVANT = "BARELY_RELEVANT"
    RELEVANT = "RELEVANT"
    IMPORTANT = "IMPORTANT"
    VITAL = "VITAL"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
        not_relevant: typing.Callable[[], T_Result],
        barely_relevant: typing.Callable[[], T_Result],
        relevant: typing.Callable[[], T_Result],
        important: typing.Callable[[], T_Result],
        vital: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.NONE:
            return none()
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.NOT_APPLICABLE:
            return not_applicable()
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.NOT_RELEVANT:
            return not_relevant()
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.BARELY_RELEVANT:
            return barely_relevant()
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.RELEVANT:
            return relevant()
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.IMPORTANT:
            return important()
        if self is RepositoryWebrefPerDocRelevanceRatingContentRelevant.VITAL:
            return vital()
