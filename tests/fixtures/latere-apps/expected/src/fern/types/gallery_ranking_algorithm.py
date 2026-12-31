

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GalleryRankingAlgorithm(enum.StrEnum):
    NEWEST = "newest"
    POPULAR = "popular"
    POPULAR_RANDOM = "popular_random"

    def visit(
        self,
        newest: typing.Callable[[], T_Result],
        popular: typing.Callable[[], T_Result],
        popular_random: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GalleryRankingAlgorithm.NEWEST:
            return newest()
        if self is GalleryRankingAlgorithm.POPULAR:
            return popular()
        if self is GalleryRankingAlgorithm.POPULAR_RANDOM:
            return popular_random()
