

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_anti_virus import UpdateScheduleUpdateScheduleAntiVirus
from .update_schedule_update_schedule_threats import UpdateScheduleUpdateScheduleThreats
from .update_schedule_update_schedule_wildfire import UpdateScheduleUpdateScheduleWildfire


class UpdateScheduleUpdateSchedule(UniversalBaseModel):
    threats: UpdateScheduleUpdateScheduleThreats
    anti_virus: UpdateScheduleUpdateScheduleAntiVirus
    wildfire: UpdateScheduleUpdateScheduleWildfire

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
