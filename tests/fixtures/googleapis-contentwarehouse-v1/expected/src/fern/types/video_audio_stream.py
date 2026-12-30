

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoAudioStream(UniversalBaseModel):
    """
    Next tag: 10
    """

    bitrate: typing.Optional[str] = pydantic.Field(default=None)
    """
    Audio bitrate in bits/s.
    """

    channels: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of audio channels.
    """

    codec_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="codecId"),
        pydantic.Field(
            alias="codecId",
            description="Audio codec ID. Uses the numeric value corresponding to the CodecId enum object, in order to avoid the dependency on vsi/videostreaminfo.proto. http://cs/symbol:CodecId%20f:google3/video/vidproc/vsi/videostreaminfo.proto",
        ),
    ] = None
    """
    Audio codec ID. Uses the numeric value corresponding to the CodecId enum object, in order to avoid the dependency on vsi/videostreaminfo.proto. http://cs/symbol:CodecId%20f:google3/video/vidproc/vsi/videostreaminfo.proto
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description='Content type of the stream. Only populated with valid "acont" xtag values at the moment. Supported acont xtag values can be found in google3/video/storage/common/xtag_validation.cc. Examples: "original", "dubbed", "descriptive", "commentary", etc.',
        ),
    ] = None
    """
    Content type of the stream. Only populated with valid "acont" xtag values at the moment. Supported acont xtag values can be found in google3/video/storage/common/xtag_validation.cc. Examples: "original", "dubbed", "descriptive", "commentary", etc.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language, examples: "eng", "en", "enG", etc.
    """

    length_sec: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lengthSec"),
        pydantic.Field(
            alias="lengthSec",
            description="Audio length, in seconds. This value is derived from metadata in the source video, and often differs from the actual duration of any given transcode. In videos without valid timestamps, this value is not calculable, and is reported as zero.",
        ),
    ] = None
    """
    Audio length, in seconds. This value is derived from metadata in the source video, and often differs from the actual duration of any given transcode. In videos without valid timestamps, this value is not calculable, and is reported as zero.
    """

    loudness1770lkfs: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="loudness1770Lkfs"), pydantic.Field(alias="loudness1770Lkfs")
    ] = None
    sample_rate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sampleRate"),
        pydantic.Field(alias="sampleRate", description="Audio sample rate."),
    ] = None
    """
    Audio sample rate.
    """

    stream_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streamIndex"),
        pydantic.Field(alias="streamIndex", description="Index of the stream in the file, 0-based."),
    ] = None
    """
    Index of the stream in the file, 0-based.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
