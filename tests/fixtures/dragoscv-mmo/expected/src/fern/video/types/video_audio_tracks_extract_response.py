

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_audio_tracks_extract_response_tracks_item import VideoAudioTracksExtractResponseTracksItem


class VideoAudioTracksExtractResponse(UniversalBaseModel):
    ok: bool
    tracks: typing.List[VideoAudioTracksExtractResponseTracksItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
