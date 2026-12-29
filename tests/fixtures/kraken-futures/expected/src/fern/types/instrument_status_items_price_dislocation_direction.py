

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InstrumentStatusItemsPriceDislocationDirection(enum.StrEnum):
    """
    The direction of the price dislocation.
    """

    ABOVE_UPPER_BOUND = "ABOVE_UPPER_BOUND"
    BELOW_LOWER_BOUND = "BELOW_LOWER_BOUND"

    def visit(
        self, above_upper_bound: typing.Callable[[], T_Result], below_lower_bound: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is InstrumentStatusItemsPriceDislocationDirection.ABOVE_UPPER_BOUND:
            return above_upper_bound()
        if self is InstrumentStatusItemsPriceDislocationDirection.BELOW_LOWER_BOUND:
            return below_lower_bound()
