

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetCreateOperator(enum.StrEnum):
    """
    Operator
    """

    GT = "gt"
    GTE = "gte"
    EQ = "eq"
    IN = "in"
    NE = "ne"
    LT = "lt"
    LTE = "lte"
    STARTS = "starts"
    ENDS = "ends"

    def visit(
        self,
        gt: typing.Callable[[], T_Result],
        gte: typing.Callable[[], T_Result],
        eq: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
        ne: typing.Callable[[], T_Result],
        lt: typing.Callable[[], T_Result],
        lte: typing.Callable[[], T_Result],
        starts: typing.Callable[[], T_Result],
        ends: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpotSetCreateOperator.GT:
            return gt()
        if self is SpotSetCreateOperator.GTE:
            return gte()
        if self is SpotSetCreateOperator.EQ:
            return eq()
        if self is SpotSetCreateOperator.IN:
            return in_()
        if self is SpotSetCreateOperator.NE:
            return ne()
        if self is SpotSetCreateOperator.LT:
            return lt()
        if self is SpotSetCreateOperator.LTE:
            return lte()
        if self is SpotSetCreateOperator.STARTS:
            return starts()
        if self is SpotSetCreateOperator.ENDS:
            return ends()
