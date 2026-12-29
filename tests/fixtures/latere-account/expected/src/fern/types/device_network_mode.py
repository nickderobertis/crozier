

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeviceNetworkMode(enum.StrEnum):
    NONE = "none"
    ALLOWLIST = "allowlist"
    OPEN = "open"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        allowlist: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeviceNetworkMode.NONE:
            return none()
        if self is DeviceNetworkMode.ALLOWLIST:
            return allowlist()
        if self is DeviceNetworkMode.OPEN:
            return open()
