

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMentionRatingsSingleMentionRatingPhraseRefer(enum.StrEnum):
    PHRASE_REFER = "PHRASE_REFER"
    PHRASE_MAYBE_REFER = "PHRASE_MAYBE_REFER"
    PHRASE_NOT_REFER = "PHRASE_NOT_REFER"

    def visit(
        self,
        phrase_refer: typing.Callable[[], T_Result],
        phrase_maybe_refer: typing.Callable[[], T_Result],
        phrase_not_refer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingPhraseRefer.PHRASE_REFER:
            return phrase_refer()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingPhraseRefer.PHRASE_MAYBE_REFER:
            return phrase_maybe_refer()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingPhraseRefer.PHRASE_NOT_REFER:
            return phrase_not_refer()
