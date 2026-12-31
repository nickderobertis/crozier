

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoDataPointType(enum.StrEnum):
    TIME = "time"
    AREA = "area"
    COUNT = "count"

    def visit(
        self,
        time: typing.Callable[[], T_Result],
        area: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValetudoDataPointType.TIME:
            return time()
        if self is ValetudoDataPointType.AREA:
            return area()
        if self is ValetudoDataPointType.COUNT:
            return count()
