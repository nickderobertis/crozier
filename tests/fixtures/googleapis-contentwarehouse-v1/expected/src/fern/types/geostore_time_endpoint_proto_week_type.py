

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTimeEndpointProtoWeekType(enum.StrEnum):
    WEEK_OF_MONTH = "WEEK_OF_MONTH"
    WEEK_OF_YEAR = "WEEK_OF_YEAR"

    def visit(
        self, week_of_month: typing.Callable[[], T_Result], week_of_year: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreTimeEndpointProtoWeekType.WEEK_OF_MONTH:
            return week_of_month()
        if self is GeostoreTimeEndpointProtoWeekType.WEEK_OF_YEAR:
            return week_of_year()
