

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOrdinalValueDelta(enum.StrEnum):
    """
    The delta in which the value increases between pages.
    """

    DELTA_HALF = "DELTA_HALF"
    DELTA_ONE = "DELTA_ONE"
    DELTA_TWO = "DELTA_TWO"

    def visit(
        self,
        delta_half: typing.Callable[[], T_Result],
        delta_one: typing.Callable[[], T_Result],
        delta_two: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocOrdinalValueDelta.DELTA_HALF:
            return delta_half()
        if self is GoodocOrdinalValueDelta.DELTA_ONE:
            return delta_one()
        if self is GoodocOrdinalValueDelta.DELTA_TWO:
            return delta_two()
