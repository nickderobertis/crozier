

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_try_best_detected_properties import EventSessionTryBestDetectedProperties
from .event_session_try_best_detected_type import EventSessionTryBestDetectedType


class EventSessionTryBestDetected(UniversalBaseModel):
    type: EventSessionTryBestDetectedType
    properties: EventSessionTryBestDetectedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
