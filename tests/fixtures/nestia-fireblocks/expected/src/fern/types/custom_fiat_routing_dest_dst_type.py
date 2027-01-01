

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomFiatRoutingDestDstType(enum.StrEnum):
    """
    The fiat account the funds are being sent to.
    """

    FIAT_ACCOUNT = "FIAT_ACCOUNT"

    def visit(self, fiat_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is CustomFiatRoutingDestDstType.FIAT_ACCOUNT:
            return fiat_account()
