

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserProxyProxyType(enum.StrEnum):
    """
    Type of user proxy.
    """

    EMULATOR = "emulator"
    SYSTEM = "system"

    def visit(self, emulator: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserProxyProxyType.EMULATOR:
            return emulator()
        if self is UserProxyProxyType.SYSTEM:
            return system()
