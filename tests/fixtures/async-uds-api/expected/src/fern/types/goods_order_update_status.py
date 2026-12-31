

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsOrderUpdateStatus(enum.StrEnum):
    """
    Order processing status.
    """

    ACCEPTED = "ACCEPTED"
    READY = "READY"

    def visit(self, accepted: typing.Callable[[], T_Result], ready: typing.Callable[[], T_Result]) -> T_Result:
        if self is GoodsOrderUpdateStatus.ACCEPTED:
            return accepted()
        if self is GoodsOrderUpdateStatus.READY:
            return ready()
