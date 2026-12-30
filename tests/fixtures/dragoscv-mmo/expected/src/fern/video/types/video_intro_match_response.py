

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_intro_match_response_match import VideoIntroMatchResponseMatch


class VideoIntroMatchResponse(UniversalBaseModel):
    ok: bool
    match: typing.Optional[VideoIntroMatchResponseMatch] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
