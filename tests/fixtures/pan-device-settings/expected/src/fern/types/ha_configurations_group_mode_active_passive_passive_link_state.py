

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupModeActivePassivePassiveLinkState(enum.StrEnum):
    """
    Passive link state
    """

    SHUTDOWN = "shutdown"
    AUTO = "auto"

    def visit(self, shutdown: typing.Callable[[], T_Result], auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupModeActivePassivePassiveLinkState.SHUTDOWN:
            return shutdown()
        if self is HaConfigurationsGroupModeActivePassivePassiveLinkState.AUTO:
            return auto()
