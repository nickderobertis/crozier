

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .alarm_actions import AlarmActions
from .temp_sens_alarm_condition import TempSensAlarmCondition


class TempSensAlarm(UniversalBaseModel):
    id: typing.Optional[str] = None
    active: typing.Optional[str] = None
    label: typing.Optional[str] = None
    triggered: typing.Optional[bool] = None
    duration: typing.Optional[float] = None
    value: typing.Optional[float] = None
    condition: typing.Optional[TempSensAlarmCondition] = None
    hysteresis: typing.Optional[float] = None
    actions: typing.Optional[AlarmActions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
