

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTimeEndpointProtoDayType(enum.StrEnum):
    DAY_OF_WEEK = "DAY_OF_WEEK"
    DAY_OF_MONTH = "DAY_OF_MONTH"
    DAY_OF_YEAR = "DAY_OF_YEAR"

    def visit(
        self,
        day_of_week: typing.Callable[[], T_Result],
        day_of_month: typing.Callable[[], T_Result],
        day_of_year: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreTimeEndpointProtoDayType.DAY_OF_WEEK:
            return day_of_week()
        if self is GeostoreTimeEndpointProtoDayType.DAY_OF_MONTH:
            return day_of_month()
        if self is GeostoreTimeEndpointProtoDayType.DAY_OF_YEAR:
            return day_of_year()
