

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RedeemAccessPassRequestKind(enum.StrEnum):
    """
    What the pass is redeemed as, the kind of the path it arrived on.
    """

    ACCESS = "access"
    FRAME = "frame"

    def visit(self, access: typing.Callable[[], T_Result], frame: typing.Callable[[], T_Result]) -> T_Result:
        if self is RedeemAccessPassRequestKind.ACCESS:
            return access()
        if self is RedeemAccessPassRequestKind.FRAME:
            return frame()
