

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.audio_video import AudioVideo
from ...types.clip_webhook import ClipWebhook
from ...types.processing_status import ProcessingStatus
from ...types.run_id import RunId


class CreateClipsResponse(ProcessingStatus):
    run_id: RunId
    source_media: AudioVideo = pydantic.Field()
    """
    Source media to create clips from
    """

    webhook: typing.Optional[ClipWebhook] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
