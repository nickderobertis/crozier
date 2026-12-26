

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset
from .search_audio_type_model import SearchAudioTypeModel


class Audio(Asset):
    """
    Representation of an audio asset.
    """

    duration_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="durationSeconds"),
        pydantic.Field(alias="durationSeconds", description="The duration of the audio file in seconds."),
    ] = None
    """
    The duration of the audio file in seconds.
    """

    audio_type: typing_extensions.Annotated[
        typing.Optional[SearchAudioTypeModel],
        FieldMetadata(alias="audioType"),
        pydantic.Field(alias="audioType", description="The type of audio (Music or SoundEffect)."),
    ] = None
    """
    The type of audio (Music or SoundEffect).
    """

    artist: typing.Optional[str] = pydantic.Field(default=None)
    """
    The audio artist.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The audio title.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
