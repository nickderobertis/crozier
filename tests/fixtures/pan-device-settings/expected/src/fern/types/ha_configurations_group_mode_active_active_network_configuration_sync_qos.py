

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos(enum.StrEnum):
    """
    Sync QoS configuration
    """

    YES = "yes"
    NO = "no"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos.YES:
            return yes()
        if self is HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos.NO:
            return no()
