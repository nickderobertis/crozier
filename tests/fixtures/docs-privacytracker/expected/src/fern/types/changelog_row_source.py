

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangelogRowSource(enum.StrEnum):
    """
    `wayback` marks a snapshot back-filled from the Internet Archive.
    """

    LIVE = "live"
    WAYBACK = "wayback"

    def visit(self, live: typing.Callable[[], T_Result], wayback: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChangelogRowSource.LIVE:
            return live()
        if self is ChangelogRowSource.WAYBACK:
            return wayback()
