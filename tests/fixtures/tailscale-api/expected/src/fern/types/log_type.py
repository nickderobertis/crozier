

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogType(enum.StrEnum):
    """
    The type of log for logging endpoints.
    """

    CONFIGURATION = "configuration"
    NETWORK = "network"

    def visit(self, configuration: typing.Callable[[], T_Result], network: typing.Callable[[], T_Result]) -> T_Result:
        if self is LogType.CONFIGURATION:
            return configuration()
        if self is LogType.NETWORK:
            return network()
