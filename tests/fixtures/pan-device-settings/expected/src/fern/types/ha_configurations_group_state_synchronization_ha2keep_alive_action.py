

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction(enum.StrEnum):
    """
    Keep-alive action
    """

    LOG_ONLY = "log-only"
    SPLIT_DATAPATH = "split-datapath"

    def visit(self, log_only: typing.Callable[[], T_Result], split_datapath: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction.LOG_ONLY:
            return log_only()
        if self is HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction.SPLIT_DATAPATH:
            return split_datapath()
