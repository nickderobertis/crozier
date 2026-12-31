

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsInterfaceHa1BackupLinkSpeed(enum.StrEnum):
    """
    HA1 backup link speed
    """

    AUTO = "auto"
    TEN = "10"
    ONE_HUNDRED = "100"
    ONE_THOUSAND = "1000"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        ten: typing.Callable[[], T_Result],
        one_hundred: typing.Callable[[], T_Result],
        one_thousand: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HaConfigurationsInterfaceHa1BackupLinkSpeed.AUTO:
            return auto()
        if self is HaConfigurationsInterfaceHa1BackupLinkSpeed.TEN:
            return ten()
        if self is HaConfigurationsInterfaceHa1BackupLinkSpeed.ONE_HUNDRED:
            return one_hundred()
        if self is HaConfigurationsInterfaceHa1BackupLinkSpeed.ONE_THOUSAND:
            return one_thousand()
