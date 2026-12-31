

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GalleryPageOrder(enum.StrEnum):
    """
    The order of `items`.
    """

    NEWEST = "newest"
    POPULAR = "popular"
    POPULAR_RANDOM = "popular_random"

    def visit(
        self,
        newest: typing.Callable[[], T_Result],
        popular: typing.Callable[[], T_Result],
        popular_random: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GalleryPageOrder.NEWEST:
            return newest()
        if self is GalleryPageOrder.POPULAR:
            return popular()
        if self is GalleryPageOrder.POPULAR_RANDOM:
            return popular_random()
