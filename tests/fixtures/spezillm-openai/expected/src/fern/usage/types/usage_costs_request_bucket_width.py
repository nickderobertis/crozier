

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageCostsRequestBucketWidth(enum.StrEnum):
    ONE_D = "1d"

    def visit(self, one_d: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageCostsRequestBucketWidth.ONE_D:
            return one_d()
