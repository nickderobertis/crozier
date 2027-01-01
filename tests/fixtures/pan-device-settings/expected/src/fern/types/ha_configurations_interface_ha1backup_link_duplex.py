

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsInterfaceHa1BackupLinkDuplex(enum.StrEnum):
    """
    HA1 backup link duplex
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
        if self is HaConfigurationsInterfaceHa1BackupLinkDuplex.AUTO:
            return auto()
        if self is HaConfigurationsInterfaceHa1BackupLinkDuplex.HALF:
            return half()
        if self is HaConfigurationsInterfaceHa1BackupLinkDuplex.FULL:
            return full()
