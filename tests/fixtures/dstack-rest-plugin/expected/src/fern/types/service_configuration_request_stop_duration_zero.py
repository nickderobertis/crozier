

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceConfigurationRequestStopDurationZero(enum.StrEnum):
    OFF = "off"

    def visit(self, off: typing.Callable[[], T_Result]) -> T_Result:
        if self is ServiceConfigurationRequestStopDurationZero.OFF:
            return off()
