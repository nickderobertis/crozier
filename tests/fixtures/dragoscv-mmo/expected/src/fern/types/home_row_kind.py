

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HomeRowKind(enum.StrEnum):
    MIXED = "mixed"
    MOVIE = "movie"
    TV = "tv"

    def visit(
        self,
        mixed: typing.Callable[[], T_Result],
        movie: typing.Callable[[], T_Result],
        tv: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HomeRowKind.MIXED:
            return mixed()
        if self is HomeRowKind.MOVIE:
            return movie()
        if self is HomeRowKind.TV:
            return tv()
