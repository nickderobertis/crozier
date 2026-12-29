

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotPolicy(enum.StrEnum):
    """
    An enumeration.
    """

    SPOT = "spot"
    ON_DEMAND = "on-demand"
    AUTO = "auto"

    def visit(
        self,
        spot: typing.Callable[[], T_Result],
        on_demand: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpotPolicy.SPOT:
            return spot()
        if self is SpotPolicy.ON_DEMAND:
            return on_demand()
        if self is SpotPolicy.AUTO:
            return auto()
