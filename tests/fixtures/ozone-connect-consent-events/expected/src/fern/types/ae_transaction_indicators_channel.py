

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsChannel(enum.StrEnum):
    """
    Where the payment has been initiated from.
    """

    WEB = "Web"
    MOBILE = "Mobile"

    def visit(self, web: typing.Callable[[], T_Result], mobile: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeTransactionIndicatorsChannel.WEB:
            return web()
        if self is AeTransactionIndicatorsChannel.MOBILE:
            return mobile()
