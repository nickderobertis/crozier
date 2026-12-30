

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_settings_device_downtime_settings_targets_item import (
    AssistantApiSettingsDeviceDowntimeSettingsTargetsItem,
)
from .assistant_api_settings_labeled_downtime_schedule import AssistantApiSettingsLabeledDowntimeSchedule


class AssistantApiSettingsDeviceDowntimeSettings(UniversalBaseModel):
    """
    Specification of times when most features on a device are disabled for certain users. During these periods, the device will respond to most interactions with something like "sorry, I'm sleeping right now". Design: go/home-ft-settings-storage PRD: go/home-family-tools-prd
    """

    schedules: typing.Optional[typing.List[AssistantApiSettingsLabeledDowntimeSchedule]] = None
    targets: typing.Optional[typing.List[AssistantApiSettingsDeviceDowntimeSettingsTargetsItem]] = pydantic.Field(
        default=None
    )
    """
    The set of users of this device that will have these downtime settings applied. Must have at least one element.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
