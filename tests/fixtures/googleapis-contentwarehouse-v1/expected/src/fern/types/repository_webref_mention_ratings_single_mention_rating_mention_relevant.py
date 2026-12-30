

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant(enum.StrEnum):
    NOT_RELEVANT = "NOT_RELEVANT"
    RELEVANT = "RELEVANT"
    CORRECT = "CORRECT"
    NOT_VALID = "NOT_VALID"

    def visit(
        self,
        not_relevant: typing.Callable[[], T_Result],
        relevant: typing.Callable[[], T_Result],
        correct: typing.Callable[[], T_Result],
        not_valid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant.NOT_RELEVANT:
            return not_relevant()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant.RELEVANT:
            return relevant()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant.CORRECT:
            return correct()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionRelevant.NOT_VALID:
            return not_valid()
