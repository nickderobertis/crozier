

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharePropertiesMonitoringStatus(enum.StrEnum):
    """
    Current monitoring status of the share.
    """

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    def visit(self, enabled: typing.Callable[[], T_Result], disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharePropertiesMonitoringStatus.ENABLED:
            return enabled()
        if self is SharePropertiesMonitoringStatus.DISABLED:
            return disabled()
