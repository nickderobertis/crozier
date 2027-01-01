

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BondStatus(enum.StrEnum):
    """
    Bond lifecycle status. `matured` is terminal: the final coupon paid principal and every unit was burned.
    """

    STAGED = "staged"
    AUCTIONING = "auctioning"
    OUTSTANDING = "outstanding"
    MATURED = "matured"

    def visit(
        self,
        staged: typing.Callable[[], T_Result],
        auctioning: typing.Callable[[], T_Result],
        outstanding: typing.Callable[[], T_Result],
        matured: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BondStatus.STAGED:
            return staged()
        if self is BondStatus.AUCTIONING:
            return auctioning()
        if self is BondStatus.OUTSTANDING:
            return outstanding()
        if self is BondStatus.MATURED:
            return matured()
