

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeviceIsolation(enum.StrEnum):
    """
    How a session's commands are confined on the computer: `process`, the operating system's sandbox, which keeps them to the granted folders.
    """

    PROCESS = "process"

    def visit(self, process: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeviceIsolation.PROCESS:
            return process()
