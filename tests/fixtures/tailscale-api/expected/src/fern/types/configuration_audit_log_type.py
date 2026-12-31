

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationAuditLogType(enum.StrEnum):
    """
    The type of log (always "CONFIG").
    """

    CONFIG = "CONFIG"

    def visit(self, config: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConfigurationAuditLogType.CONFIG:
            return config()
