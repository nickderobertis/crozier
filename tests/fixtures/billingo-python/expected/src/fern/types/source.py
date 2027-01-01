

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Source(enum.StrEnum):
    ALL = "all"
    MANUAL = "manual"
    NAV = "nav"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        nav: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Source.ALL:
            return all_()
        if self is Source.MANUAL:
            return manual()
        if self is Source.NAV:
            return nav()
