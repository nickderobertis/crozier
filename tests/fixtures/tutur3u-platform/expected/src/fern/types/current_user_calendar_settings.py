

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .current_user_calendar_settings_first_day_of_week import CurrentUserCalendarSettingsFirstDayOfWeek
from .current_user_calendar_settings_time_format import CurrentUserCalendarSettingsTimeFormat


class CurrentUserCalendarSettings(UniversalBaseModel):
    timezone: str
    first_day_of_week: CurrentUserCalendarSettingsFirstDayOfWeek
    time_format: CurrentUserCalendarSettingsTimeFormat

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
