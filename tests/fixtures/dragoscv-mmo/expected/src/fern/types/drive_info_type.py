

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DriveInfoType(enum.StrEnum):
    FIXED = "fixed"
    REMOVABLE = "removable"
    NETWORK = "network"
    UNKNOWN = "unknown"

    def visit(
        self,
        fixed: typing.Callable[[], T_Result],
        removable: typing.Callable[[], T_Result],
        network: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DriveInfoType.FIXED:
            return fixed()
        if self is DriveInfoType.REMOVABLE:
            return removable()
        if self is DriveInfoType.NETWORK:
            return network()
        if self is DriveInfoType.UNKNOWN:
            return unknown()
