

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TcpSettingsTcpSiptcpCleartextProxy(enum.StrEnum):
    """
    SIP TCP cleartext action (`'0'` = Always Off, `'1'` = Always Enabled, `'2'` = Automatically enable proxy when needed)
    """

    ZERO = "0"
    TWO = "2"
    THREE = "3"

    def visit(
        self,
        zero: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        three: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TcpSettingsTcpSiptcpCleartextProxy.ZERO:
            return zero()
        if self is TcpSettingsTcpSiptcpCleartextProxy.TWO:
            return two()
        if self is TcpSettingsTcpSiptcpCleartextProxy.THREE:
            return three()
