

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeStandingOrderStandingOrderStatusCode(enum.StrEnum):
    """
    Specifies the status of the standing order in code form.
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is CbuaeStandingOrderStandingOrderStatusCode.ACTIVE:
            return active()
        if self is CbuaeStandingOrderStandingOrderStatusCode.INACTIVE:
            return inactive()
