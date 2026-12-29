

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IoTRolePropertiesRoleStatus(enum.StrEnum):
    """
    Role status.
    """

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    def visit(self, enabled: typing.Callable[[], T_Result], disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is IoTRolePropertiesRoleStatus.ENABLED:
            return enabled()
        if self is IoTRolePropertiesRoleStatus.DISABLED:
            return disabled()
