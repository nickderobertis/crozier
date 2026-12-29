

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DriveType(enum.StrEnum):
    FIXED = "fixed"
    REMOVABLE = "removable"
    NETWORK = "network"
    ROOT = "root"
    HOME = "home"
    UNKNOWN = "unknown"

    def visit(
        self,
        fixed: typing.Callable[[], T_Result],
        removable: typing.Callable[[], T_Result],
        network: typing.Callable[[], T_Result],
        root: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DriveType.FIXED:
            return fixed()
        if self is DriveType.REMOVABLE:
            return removable()
        if self is DriveType.NETWORK:
            return network()
        if self is DriveType.ROOT:
            return root()
        if self is DriveType.HOME:
            return home()
        if self is DriveType.UNKNOWN:
            return unknown()
