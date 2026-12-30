

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceInfoLogDistance(enum.StrEnum):
    """
    LINT.ThenChange(//depot/google3/assistant/context/proto/device_arbitration.proto:EstimatedRelativeDistance)
    """

    UNKNOWN_DISTANCE = "UNKNOWN_DISTANCE"
    CLOSEST = "CLOSEST"
    EQUALLY_CLOSE = "EQUALLY_CLOSE"
    FURTHER = "FURTHER"

    def visit(
        self,
        unknown_distance: typing.Callable[[], T_Result],
        closest: typing.Callable[[], T_Result],
        equally_close: typing.Callable[[], T_Result],
        further: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceInfoLogDistance.UNKNOWN_DISTANCE:
            return unknown_distance()
        if self is AssistantLogsDeviceInfoLogDistance.CLOSEST:
            return closest()
        if self is AssistantLogsDeviceInfoLogDistance.EQUALLY_CLOSE:
            return equally_close()
        if self is AssistantLogsDeviceInfoLogDistance.FURTHER:
            return further()
