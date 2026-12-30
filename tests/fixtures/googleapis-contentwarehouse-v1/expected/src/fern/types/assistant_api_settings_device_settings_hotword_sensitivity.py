

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsHotwordSensitivity(enum.StrEnum):
    """
    The level of hotword sensitivity. go/hotword-sensitivity-prd
    """

    UNKNOWN_HOTWORD_SENSITIVITY = "UNKNOWN_HOTWORD_SENSITIVITY"
    HOTWORD_SENSITIVITY_LOW = "HOTWORD_SENSITIVITY_LOW"
    HOTWORD_SENSITIVITY_NORMAL = "HOTWORD_SENSITIVITY_NORMAL"
    HOTWORD_SENSITIVITY_HIGH = "HOTWORD_SENSITIVITY_HIGH"
    HOTWORD_SENSITIVITY_LOW2 = "HOTWORD_SENSITIVITY_LOW_2"
    HOTWORD_SENSITIVITY_HIGH2 = "HOTWORD_SENSITIVITY_HIGH_2"

    def visit(
        self,
        unknown_hotword_sensitivity: typing.Callable[[], T_Result],
        hotword_sensitivity_low: typing.Callable[[], T_Result],
        hotword_sensitivity_normal: typing.Callable[[], T_Result],
        hotword_sensitivity_high: typing.Callable[[], T_Result],
        hotword_sensitivity_low2: typing.Callable[[], T_Result],
        hotword_sensitivity_high2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceSettingsHotwordSensitivity.UNKNOWN_HOTWORD_SENSITIVITY:
            return unknown_hotword_sensitivity()
        if self is AssistantApiSettingsDeviceSettingsHotwordSensitivity.HOTWORD_SENSITIVITY_LOW:
            return hotword_sensitivity_low()
        if self is AssistantApiSettingsDeviceSettingsHotwordSensitivity.HOTWORD_SENSITIVITY_NORMAL:
            return hotword_sensitivity_normal()
        if self is AssistantApiSettingsDeviceSettingsHotwordSensitivity.HOTWORD_SENSITIVITY_HIGH:
            return hotword_sensitivity_high()
        if self is AssistantApiSettingsDeviceSettingsHotwordSensitivity.HOTWORD_SENSITIVITY_LOW2:
            return hotword_sensitivity_low2()
        if self is AssistantApiSettingsDeviceSettingsHotwordSensitivity.HOTWORD_SENSITIVITY_HIGH2:
            return hotword_sensitivity_high2()
