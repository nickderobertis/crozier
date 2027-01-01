

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsInterfaceHa2BackupLinkSpeed(enum.StrEnum):
    """
    HA2 backup link speed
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
        if self is HaConfigurationsInterfaceHa2BackupLinkSpeed.AUTO:
            return auto()
        if self is HaConfigurationsInterfaceHa2BackupLinkSpeed.TEN:
            return ten()
        if self is HaConfigurationsInterfaceHa2BackupLinkSpeed.ONE_HUNDRED:
            return one_hundred()
        if self is HaConfigurationsInterfaceHa2BackupLinkSpeed.ONE_THOUSAND:
            return one_thousand()
