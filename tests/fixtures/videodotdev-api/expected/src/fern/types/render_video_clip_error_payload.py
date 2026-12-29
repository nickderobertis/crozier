

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .render_video_clip_error_payload_body import RenderVideoClipErrorPayloadBody
from .render_video_clip_error_payload_event import RenderVideoClipErrorPayloadEvent


class RenderVideoClipErrorPayload(UniversalBaseModel):
    event: RenderVideoClipErrorPayloadEvent
    body: RenderVideoClipErrorPayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
