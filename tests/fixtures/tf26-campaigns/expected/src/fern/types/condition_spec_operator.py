

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConditionSpecOperator(enum.StrEnum):
    LT = "lt"
    LTE = "lte"
    GT = "gt"
    GTE = "gte"

    def visit(
        self,
        lt: typing.Callable[[], T_Result],
        lte: typing.Callable[[], T_Result],
        gt: typing.Callable[[], T_Result],
        gte: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConditionSpecOperator.LT:
            return lt()
        if self is ConditionSpecOperator.LTE:
            return lte()
        if self is ConditionSpecOperator.GT:
            return gt()
        if self is ConditionSpecOperator.GTE:
            return gte()
