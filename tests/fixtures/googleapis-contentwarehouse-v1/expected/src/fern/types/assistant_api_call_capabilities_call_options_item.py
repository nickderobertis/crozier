

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCallCapabilitiesCallOptionsItem(enum.StrEnum):
    UNSPECIFIED_CALL_OPTION = "UNSPECIFIED_CALL_OPTION"
    SPEAKERPHONE = "SPEAKERPHONE"
    BLUETOOTH = "BLUETOOTH"
    HEADSET = "HEADSET"

    def visit(
        self,
        unspecified_call_option: typing.Callable[[], T_Result],
        speakerphone: typing.Callable[[], T_Result],
        bluetooth: typing.Callable[[], T_Result],
        headset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCallCapabilitiesCallOptionsItem.UNSPECIFIED_CALL_OPTION:
            return unspecified_call_option()
        if self is AssistantApiCallCapabilitiesCallOptionsItem.SPEAKERPHONE:
            return speakerphone()
        if self is AssistantApiCallCapabilitiesCallOptionsItem.BLUETOOTH:
            return bluetooth()
        if self is AssistantApiCallCapabilitiesCallOptionsItem.HEADSET:
            return headset()
