

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AudioVideoMediaInfo_Video(UniversalBaseModel):
    type: typing.Literal["video"] = "video"
    duration_ms: typing.Optional[float] = None
    fps: typing.Optional[float] = None
    frame_count: typing.Optional[float] = None
    width: typing.Optional[float] = None
    height: typing.Optional[float] = None
    channels: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AudioVideoMediaInfo_Audio(UniversalBaseModel):
    type: typing.Literal["audio"] = "audio"
    duration_ms: typing.Optional[float] = None
    channels: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AudioVideoMediaInfo = typing_extensions.Annotated[
    typing.Union[AudioVideoMediaInfo_Video, AudioVideoMediaInfo_Audio], pydantic.Field(discriminator="type")
]
