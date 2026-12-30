

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceInfoLogConnectivity(enum.StrEnum):
    UNKNOWN_CONNECTIVITY = "UNKNOWN_CONNECTIVITY"
    ONLINE_STATE = "ONLINE_STATE"
    OFFLINE_STATE = "OFFLINE_STATE"

    def visit(
        self,
        unknown_connectivity: typing.Callable[[], T_Result],
        online_state: typing.Callable[[], T_Result],
        offline_state: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceInfoLogConnectivity.UNKNOWN_CONNECTIVITY:
            return unknown_connectivity()
        if self is AssistantLogsDeviceInfoLogConnectivity.ONLINE_STATE:
            return online_state()
        if self is AssistantLogsDeviceInfoLogConnectivity.OFFLINE_STATE:
            return offline_state()
