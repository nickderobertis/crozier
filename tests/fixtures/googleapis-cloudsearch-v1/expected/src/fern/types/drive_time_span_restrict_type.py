

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DriveTimeSpanRestrictType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    TODAY = "TODAY"
    YESTERDAY = "YESTERDAY"
    LAST7DAYS = "LAST_7_DAYS"
    LAST30DAYS = "LAST_30_DAYS"
    LAST90DAYS = "LAST_90_DAYS"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        today: typing.Callable[[], T_Result],
        yesterday: typing.Callable[[], T_Result],
        last7days: typing.Callable[[], T_Result],
        last30days: typing.Callable[[], T_Result],
        last90days: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DriveTimeSpanRestrictType.UNSPECIFIED:
            return unspecified()
        if self is DriveTimeSpanRestrictType.TODAY:
            return today()
        if self is DriveTimeSpanRestrictType.YESTERDAY:
            return yesterday()
        if self is DriveTimeSpanRestrictType.LAST7DAYS:
            return last7days()
        if self is DriveTimeSpanRestrictType.LAST30DAYS:
            return last30days()
        if self is DriveTimeSpanRestrictType.LAST90DAYS:
            return last90days()
