

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsListRequestIncludeCounts(enum.StrEnum):
    """
    When `true` or `1`, include per-status counts (requires `account_id`)
    """

    ZERO = "0"
    ONE = "1"
    TRUE = "true"
    FALSE = "false"

    def visit(
        self,
        zero: typing.Callable[[], T_Result],
        one: typing.Callable[[], T_Result],
        true: typing.Callable[[], T_Result],
        false: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DepositsListRequestIncludeCounts.ZERO:
            return zero()
        if self is DepositsListRequestIncludeCounts.ONE:
            return one()
        if self is DepositsListRequestIncludeCounts.TRUE:
            return true()
        if self is DepositsListRequestIncludeCounts.FALSE:
            return false()
