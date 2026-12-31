

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_frame_rate import VideoFrameRate


class Video(UniversalBaseModel):
    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration of the file in milliseconds
    """

    frame_rate: typing_extensions.Annotated[
        typing.Optional[VideoFrameRate],
        FieldMetadata(alias="frameRate"),
        pydantic.Field(alias="frameRate", description="Frame rate of the video"),
    ] = None
    """
    Frame rate of the video
    """

    audio_channels: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="audioChannels"),
        pydantic.Field(alias="audioChannels", description="Number of audio channels"),
    ] = None
    """
    Number of audio channels
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    audio_bits_per_sample: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="audioBitsPerSample"),
        pydantic.Field(alias="audioBitsPerSample", description="Number of audio bits per sample"),
    ] = None
    """
    Number of audio bits per sample
    """

    four_cc: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fourCC"),
        pydantic.Field(alias="fourCC", description="'Four character code' name of the video format"),
    ] = None
    """
    'Four character code' name of the video format
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Width of the video, in pixels
    """

    audio_format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioFormat"),
        pydantic.Field(alias="audioFormat", description="Name of the audio format (AAC, MP3, etc.)"),
    ] = None
    """
    Name of the audio format (AAC, MP3, etc.)
    """

    bitrate: typing.Optional[int] = pydantic.Field(default=None)
    """
    Bit rate of the video in bits per second
    """

    audio_samples_per_second: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="audioSamplesPerSecond"),
        pydantic.Field(alias="audioSamplesPerSecond", description="Number of audio samples per second"),
    ] = None
    """
    Number of audio samples per second
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Height of the video, in pixels
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
