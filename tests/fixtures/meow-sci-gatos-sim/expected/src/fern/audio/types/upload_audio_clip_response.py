

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .upload_audio_clip_response_outcome import UploadAudioClipResponseOutcome


class UploadAudioClipResponse(UniversalBaseModel):
    outcome: UploadAudioClipResponseOutcome
    name: str
    bytes: int
    ready: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
