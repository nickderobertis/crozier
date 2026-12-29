

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auto_clips_error_payload_body import AutoClipsErrorPayloadBody
from .auto_clips_error_payload_event import AutoClipsErrorPayloadEvent


class AutoClipsErrorPayload(UniversalBaseModel):
    event: AutoClipsErrorPayloadEvent
    body: AutoClipsErrorPayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
