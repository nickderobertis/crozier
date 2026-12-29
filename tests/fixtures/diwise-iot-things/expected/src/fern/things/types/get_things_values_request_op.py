

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsValuesRequestOp(enum.StrEnum):
    EQ = "eq"
    NE = "ne"
    GT = "gt"
    LT = "lt"

    def visit(
        self,
        eq: typing.Callable[[], T_Result],
        ne: typing.Callable[[], T_Result],
        gt: typing.Callable[[], T_Result],
        lt: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetThingsValuesRequestOp.EQ:
            return eq()
        if self is GetThingsValuesRequestOp.NE:
            return ne()
        if self is GetThingsValuesRequestOp.GT:
            return gt()
        if self is GetThingsValuesRequestOp.LT:
            return lt()
