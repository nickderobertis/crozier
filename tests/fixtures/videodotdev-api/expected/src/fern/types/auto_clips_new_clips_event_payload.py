

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auto_clips_new_clips_event_payload_body import AutoClipsNewClipsEventPayloadBody
from .auto_clips_new_clips_event_payload_event import AutoClipsNewClipsEventPayloadEvent


class AutoClipsNewClipsEventPayload(UniversalBaseModel):
    event: AutoClipsNewClipsEventPayloadEvent
    body: AutoClipsNewClipsEventPayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
