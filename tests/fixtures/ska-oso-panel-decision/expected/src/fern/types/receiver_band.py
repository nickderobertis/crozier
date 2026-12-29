

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReceiverBand(enum.StrEnum):
    """
    ReceiverBand is an enumeration of SKA MID receiver bands.
    """

    ONE = "1"
    TWO = "2"
    FIVE_A = "5a"
    FIVE_B = "5b"

    def visit(
        self,
        one: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        five_a: typing.Callable[[], T_Result],
        five_b: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReceiverBand.ONE:
            return one()
        if self is ReceiverBand.TWO:
            return two()
        if self is ReceiverBand.FIVE_A:
            return five_a()
        if self is ReceiverBand.FIVE_B:
            return five_b()
