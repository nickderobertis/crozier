

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeviceStatus(enum.StrEnum):
    """
    `online` while the computer serves its environment, `offline` while it does not, and `unknown` when its state could not be read.
    """

    ONLINE = "online"
    OFFLINE = "offline"
    UNKNOWN = "unknown"

    def visit(
        self,
        online: typing.Callable[[], T_Result],
        offline: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeviceStatus.ONLINE:
            return online()
        if self is DeviceStatus.OFFLINE:
            return offline()
        if self is DeviceStatus.UNKNOWN:
            return unknown()
