

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DecideReportRequestAction(enum.StrEnum):
    NONE = "none"
    REMOVE_LISTING = "remove_listing"
    PAUSE = "pause"
    TAKEDOWN = "takedown"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        remove_listing: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        takedown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DecideReportRequestAction.NONE:
            return none()
        if self is DecideReportRequestAction.REMOVE_LISTING:
            return remove_listing()
        if self is DecideReportRequestAction.PAUSE:
            return pause()
        if self is DecideReportRequestAction.TAKEDOWN:
            return takedown()
