

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trigger_type_enum import TriggerTypeEnum


class StageTrigger(UniversalBaseModel):
    id: typing.Optional[int] = None
    trigger_type: typing.Optional[TriggerTypeEnum] = None
    trigger_body: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
