

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .clip import Clip
from .render_id import RenderId
from .render_video import RenderVideo
from .render_video_clip_complete_payload_body_status import RenderVideoClipCompletePayloadBodyStatus
from .video import Video
from .webhook import Webhook


class RenderVideoClipCompletePayloadBody(RenderVideo):
    status: RenderVideoClipCompletePayloadBodyStatus
    render_id: RenderId
    source_clip: Clip = pydantic.Field()
    """
    Source clip to render
    """

    rendered_media: Video = pydantic.Field()
    """
    Rendered media info
    """

    webhook: typing.Optional[Webhook] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
