

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bluray_disc_spec import BlurayDiscSpec
from .bluray_playback_spec import BlurayPlaybackSpec
from .bluray_video_spec import BlurayVideoSpec


class BluraySpecs(UniversalBaseModel):
    audio: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Audio"), pydantic.Field(alias="Audio")]
    discs: typing_extensions.Annotated[BlurayDiscSpec, FieldMetadata(alias="Discs"), pydantic.Field(alias="Discs")]
    playback: typing_extensions.Annotated[
        BlurayPlaybackSpec, FieldMetadata(alias="Playback"), pydantic.Field(alias="Playback")
    ]
    subtitles: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Subtitles"), pydantic.Field(alias="Subtitles")
    ]
    video: typing_extensions.Annotated[BlurayVideoSpec, FieldMetadata(alias="Video"), pydantic.Field(alias="Video")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
