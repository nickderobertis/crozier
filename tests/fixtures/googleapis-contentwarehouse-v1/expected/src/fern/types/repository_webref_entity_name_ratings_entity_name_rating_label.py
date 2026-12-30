

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefEntityNameRatingsEntityNameRatingLabel(enum.StrEnum):
    LABEL_UNSPECIFIED = "LABEL_UNSPECIFIED"
    LABEL_GOOD = "LABEL_GOOD"
    LABEL_BAD = "LABEL_BAD"
    LABEL_I_DONT_KNOW = "LABEL_I_DONT_KNOW"

    def visit(
        self,
        label_unspecified: typing.Callable[[], T_Result],
        label_good: typing.Callable[[], T_Result],
        label_bad: typing.Callable[[], T_Result],
        label_i_dont_know: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingLabel.LABEL_UNSPECIFIED:
            return label_unspecified()
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingLabel.LABEL_GOOD:
            return label_good()
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingLabel.LABEL_BAD:
            return label_bad()
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingLabel.LABEL_I_DONT_KNOW:
            return label_i_dont_know()
