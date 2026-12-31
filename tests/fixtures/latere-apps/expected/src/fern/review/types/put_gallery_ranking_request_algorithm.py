

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutGalleryRankingRequestAlgorithm(enum.StrEnum):
    NEWEST = "newest"
    POPULAR = "popular"
    POPULAR_RANDOM = "popular_random"

    def visit(
        self,
        newest: typing.Callable[[], T_Result],
        popular: typing.Callable[[], T_Result],
        popular_random: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutGalleryRankingRequestAlgorithm.NEWEST:
            return newest()
        if self is PutGalleryRankingRequestAlgorithm.POPULAR:
            return popular()
        if self is PutGalleryRankingRequestAlgorithm.POPULAR_RANDOM:
            return popular_random()
