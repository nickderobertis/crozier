

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMentionRatingsSingleMentionRatingTopicMentionedInResultItem(enum.StrEnum):
    RESULT_MENTIONED = "RESULT_MENTIONED"
    RESULT_MAYBE_MENTIONED = "RESULT_MAYBE_MENTIONED"
    RESULT_NOT_MENTIONED = "RESULT_NOT_MENTIONED"

    def visit(
        self,
        result_mentioned: typing.Callable[[], T_Result],
        result_maybe_mentioned: typing.Callable[[], T_Result],
        result_not_mentioned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingTopicMentionedInResultItem.RESULT_MENTIONED:
            return result_mentioned()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingTopicMentionedInResultItem.RESULT_MAYBE_MENTIONED:
            return result_maybe_mentioned()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingTopicMentionedInResultItem.RESULT_NOT_MENTIONED:
            return result_not_mentioned()
