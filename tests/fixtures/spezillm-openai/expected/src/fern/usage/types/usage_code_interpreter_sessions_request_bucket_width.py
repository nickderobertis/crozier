

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageCodeInterpreterSessionsRequestBucketWidth(enum.StrEnum):
    ONE_M = "1m"
    ONE_H = "1h"
    ONE_D = "1d"

    def visit(
        self,
        one_m: typing.Callable[[], T_Result],
        one_h: typing.Callable[[], T_Result],
        one_d: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsageCodeInterpreterSessionsRequestBucketWidth.ONE_M:
            return one_m()
        if self is UsageCodeInterpreterSessionsRequestBucketWidth.ONE_H:
            return one_h()
        if self is UsageCodeInterpreterSessionsRequestBucketWidth.ONE_D:
            return one_d()
