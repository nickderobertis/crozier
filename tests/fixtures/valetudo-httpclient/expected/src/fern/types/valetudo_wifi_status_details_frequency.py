

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoWifiStatusDetailsFrequency(enum.StrEnum):
    TWO4GHZ = "2.4ghz"
    FIVE_GHZ = "5ghz"

    def visit(self, two4ghz: typing.Callable[[], T_Result], five_ghz: typing.Callable[[], T_Result]) -> T_Result:
        if self is ValetudoWifiStatusDetailsFrequency.TWO4GHZ:
            return two4ghz()
        if self is ValetudoWifiStatusDetailsFrequency.FIVE_GHZ:
            return five_ghz()
