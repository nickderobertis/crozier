

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromLocalDevice(enum.StrEnum):
    """
    Indicates the state of media focus from a separate local device.
    """

    NO_FOCUS = "NO_FOCUS"
    HARD_FOCUS = "HARD_FOCUS"
    SOFT_FOCUS = "SOFT_FOCUS"

    def visit(
        self,
        no_focus: typing.Callable[[], T_Result],
        hard_focus: typing.Callable[[], T_Result],
        soft_focus: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromLocalDevice.NO_FOCUS:
            return no_focus()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromLocalDevice.HARD_FOCUS:
            return hard_focus()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromLocalDevice.SOFT_FOCUS:
            return soft_focus()
