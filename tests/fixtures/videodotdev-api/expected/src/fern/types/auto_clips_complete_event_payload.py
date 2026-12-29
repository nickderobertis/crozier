

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auto_clips_complete_event_payload_body import AutoClipsCompleteEventPayloadBody
from .auto_clips_complete_event_payload_event import AutoClipsCompleteEventPayloadEvent


class AutoClipsCompleteEventPayload(UniversalBaseModel):
    event: AutoClipsCompleteEventPayloadEvent
    body: AutoClipsCompleteEventPayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
