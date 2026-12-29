

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefRangeAnnotationsType(enum.StrEnum):
    """
    The type of ranges contained in this message.
    """

    STOPWORDS = "STOPWORDS"
    SHOPPING_STOPWORDS = "SHOPPING_STOPWORDS"

    def visit(
        self, stopwords: typing.Callable[[], T_Result], shopping_stopwords: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RepositoryWebrefRangeAnnotationsType.STOPWORDS:
            return stopwords()
        if self is RepositoryWebrefRangeAnnotationsType.SHOPPING_STOPWORDS:
            return shopping_stopwords()
