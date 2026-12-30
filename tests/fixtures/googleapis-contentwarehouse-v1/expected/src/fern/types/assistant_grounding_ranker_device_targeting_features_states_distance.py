

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance(enum.StrEnum):
    """
    The distance of the device relative to others that hear the user's OKG.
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
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance.UNKNOWN_DISTANCE:
            return unknown_distance()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance.CLOSEST:
            return closest()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance.EQUALLY_CLOSE:
            return equally_close()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance.FURTHER:
            return further()
