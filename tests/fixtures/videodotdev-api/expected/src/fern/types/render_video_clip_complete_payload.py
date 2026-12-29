

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .render_video_clip_complete_payload_body import RenderVideoClipCompletePayloadBody
from .render_video_clip_complete_payload_event import RenderVideoClipCompletePayloadEvent


class RenderVideoClipCompletePayload(UniversalBaseModel):
    event: RenderVideoClipCompletePayloadEvent
    body: RenderVideoClipCompletePayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
