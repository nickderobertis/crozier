

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_health_event_reason import FeatureHealthEventReason
from .feature_health_event_type_enum import FeatureHealthEventTypeEnum


class FeatureHealthEvent(UniversalBaseModel):
    id: typing.Optional[int] = None
    created_at: typing.Optional[dt.datetime] = None
    environment: typing.Optional[int] = None
    feature: typing.Optional[int] = None
    provider_name: typing.Optional[str] = None
    reason: typing.Optional[FeatureHealthEventReason] = None
    type: typing.Optional[FeatureHealthEventTypeEnum] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
