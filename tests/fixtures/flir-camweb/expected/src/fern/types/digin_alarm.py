

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .alarm_actions import AlarmActions


class DiginAlarm(UniversalBaseModel):
    id: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    triggered: typing.Optional[bool] = None
    value: typing.Optional[bool] = None
    actions: typing.Optional[AlarmActions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
