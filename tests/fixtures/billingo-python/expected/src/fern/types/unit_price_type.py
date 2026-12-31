

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UnitPriceType(enum.StrEnum):
    GROSS = "gross"
    NET = "net"

    def visit(self, gross: typing.Callable[[], T_Result], net: typing.Callable[[], T_Result]) -> T_Result:
        if self is UnitPriceType.GROSS:
            return gross()
        if self is UnitPriceType.NET:
            return net()
