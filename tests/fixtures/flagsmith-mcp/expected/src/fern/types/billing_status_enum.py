

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BillingStatusEnum(enum.StrEnum):
    """
    * `ACTIVE` - Active
    * `DUNNING` - Dunning
    """

    ACTIVE = "ACTIVE"
    DUNNING = "DUNNING"

    def visit(self, active: typing.Callable[[], T_Result], dunning: typing.Callable[[], T_Result]) -> T_Result:
        if self is BillingStatusEnum.ACTIVE:
            return active()
        if self is BillingStatusEnum.DUNNING:
            return dunning()
