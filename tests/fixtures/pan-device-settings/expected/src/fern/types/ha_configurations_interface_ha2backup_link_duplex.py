

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsInterfaceHa2BackupLinkDuplex(enum.StrEnum):
    """
    HA2 backup link duplex
    """

    AUTO = "auto"
    HALF = "half"
    FULL = "full"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        half: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HaConfigurationsInterfaceHa2BackupLinkDuplex.AUTO:
            return auto()
        if self is HaConfigurationsInterfaceHa2BackupLinkDuplex.HALF:
            return half()
        if self is HaConfigurationsInterfaceHa2BackupLinkDuplex.FULL:
            return full()
