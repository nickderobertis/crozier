

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TelescopeType(enum.StrEnum):
    SKA_MID = "ska_mid"
    SKA_LOW = "ska_low"
    MEER_KAT = "MeerKAT"

    def visit(
        self,
        ska_mid: typing.Callable[[], T_Result],
        ska_low: typing.Callable[[], T_Result],
        meer_kat: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TelescopeType.SKA_MID:
            return ska_mid()
        if self is TelescopeType.SKA_LOW:
            return ska_low()
        if self is TelescopeType.MEER_KAT:
            return meer_kat()
