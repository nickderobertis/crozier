

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromHearingDevice(enum.StrEnum):
    """
    Indicates the state of media focus from a separate non-local hearing device.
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
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromHearingDevice.NO_FOCUS:
            return no_focus()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromHearingDevice.HARD_FOCUS:
            return hard_focus()
        if self is AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromHearingDevice.SOFT_FOCUS:
            return soft_focus()
