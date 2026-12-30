

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_settings_downtime_period import AssistantApiSettingsDowntimePeriod


class AssistantApiSettingsDowntimeSchedule(UniversalBaseModel):
    """
    Specification of when downtime is enabled on different days of the week. Contains up to 7 DowntimePeriod messages, up to one per day of the week.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if this downtime schedule should be enabled.
    """

    periods: typing.Optional[typing.List[AssistantApiSettingsDowntimePeriod]] = pydantic.Field(default=None)
    """
    Downtime entries for the days of the week, in no particular order. There can be at most one period defined for each day of the week. Days of the week with no explicit period defined are treated as disabled, so the device is available all day (modulo an end time that may spill over from the previous day).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
