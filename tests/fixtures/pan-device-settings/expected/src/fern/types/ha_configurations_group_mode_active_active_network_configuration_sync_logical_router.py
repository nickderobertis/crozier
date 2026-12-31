

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter(enum.StrEnum):
    """
    Sync logical router configuration
    """

    YES = "yes"
    NO = "no"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter.YES:
            return yes()
        if self is HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter.NO:
            return no()
