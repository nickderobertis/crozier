

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SkuName(enum.StrEnum):
    """
    SKU name.
    """

    GATEWAY = "Gateway"
    EDGE = "Edge"

    def visit(self, gateway: typing.Callable[[], T_Result], edge: typing.Callable[[], T_Result]) -> T_Result:
        if self is SkuName.GATEWAY:
            return gateway()
        if self is SkuName.EDGE:
            return edge()
