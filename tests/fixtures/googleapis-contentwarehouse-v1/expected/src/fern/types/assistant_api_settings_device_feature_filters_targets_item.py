

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceFeatureFiltersTargetsItem(enum.StrEnum):
    UNKNOWN_DEVICE_SUPERVISION_TARGET = "UNKNOWN_DEVICE_SUPERVISION_TARGET"
    EVERYONE = "EVERYONE"
    KID_ACCOUNTS = "KID_ACCOUNTS"
    GUESTS = "GUESTS"

    def visit(
        self,
        unknown_device_supervision_target: typing.Callable[[], T_Result],
        everyone: typing.Callable[[], T_Result],
        kid_accounts: typing.Callable[[], T_Result],
        guests: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceFeatureFiltersTargetsItem.UNKNOWN_DEVICE_SUPERVISION_TARGET:
            return unknown_device_supervision_target()
        if self is AssistantApiSettingsDeviceFeatureFiltersTargetsItem.EVERYONE:
            return everyone()
        if self is AssistantApiSettingsDeviceFeatureFiltersTargetsItem.KID_ACCOUNTS:
            return kid_accounts()
        if self is AssistantApiSettingsDeviceFeatureFiltersTargetsItem.GUESTS:
            return guests()
