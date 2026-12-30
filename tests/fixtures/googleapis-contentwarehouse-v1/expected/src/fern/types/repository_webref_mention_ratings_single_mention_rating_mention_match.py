

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMentionRatingsSingleMentionRatingMentionMatch(enum.StrEnum):
    SUBPART = "SUBPART"
    SUPER = "SUPER"
    EXACT = "EXACT"

    def visit(
        self,
        subpart: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
        exact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionMatch.SUBPART:
            return subpart()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionMatch.SUPER:
            return super()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingMentionMatch.EXACT:
            return exact()
