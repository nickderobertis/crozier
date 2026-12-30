

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AvailabilitySource(enum.StrEnum):
    MOTN = "motn"
    TMDB = "tmdb"
    NONE = "none"

    def visit(
        self,
        motn: typing.Callable[[], T_Result],
        tmdb: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AvailabilitySource.MOTN:
            return motn()
        if self is AvailabilitySource.TMDB:
            return tmdb()
        if self is AvailabilitySource.NONE:
            return none()
