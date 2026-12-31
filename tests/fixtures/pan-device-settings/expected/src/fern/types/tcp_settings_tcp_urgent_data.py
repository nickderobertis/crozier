

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TcpSettingsTcpUrgentData(enum.StrEnum):
    """
    Urgent data flag action
    """

    CLEAR = "clear"
    OOBINLINE = "oobinline"

    def visit(self, clear: typing.Callable[[], T_Result], oobinline: typing.Callable[[], T_Result]) -> T_Result:
        if self is TcpSettingsTcpUrgentData.CLEAR:
            return clear()
        if self is TcpSettingsTcpUrgentData.OOBINLINE:
            return oobinline()
