

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .audio_video import AudioVideo
from .clip_params import ClipParams


class Clip(ClipParams):
    clip_id: str = pydantic.Field()
    """
    Identifier for the clip
    """

    duration_ms: float = pydantic.Field()
    """
    Duration of the clip in milliseconds
    """

    source_media: AudioVideo = pydantic.Field()
    """
    Source media to create clip from
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
