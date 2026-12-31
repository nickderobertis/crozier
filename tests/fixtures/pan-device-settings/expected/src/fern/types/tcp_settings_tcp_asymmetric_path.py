

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TcpSettingsTcpAsymmetricPath(enum.StrEnum):
    """
    Asymmetric path action
    """

    DROP = "drop"
    BYPASS = "bypass"

    def visit(self, drop: typing.Callable[[], T_Result], bypass: typing.Callable[[], T_Result]) -> T_Result:
        if self is TcpSettingsTcpAsymmetricPath.DROP:
            return drop()
        if self is TcpSettingsTcpAsymmetricPath.BYPASS:
            return bypass()
