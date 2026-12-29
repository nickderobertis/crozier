

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.clip import Clip
from ...types.processing_status import ProcessingStatus
from ...types.render_id import RenderId
from ...types.render_video import RenderVideo
from ...types.webhook import Webhook
from .render_clips_response_rendered_media import RenderClipsResponseRenderedMedia


class RenderClipsResponse(RenderVideo, ProcessingStatus):
    render_id: RenderId
    source_clip: Clip = pydantic.Field()
    """
    Source clip to render
    """

    rendered_media: RenderClipsResponseRenderedMedia = pydantic.Field()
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
