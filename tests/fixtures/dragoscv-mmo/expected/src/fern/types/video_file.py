

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .audio_track import AudioTrack
from .parsed_filename import ParsedFilename
from .subtitle_track import SubtitleTrack
from .video_file_hdr import VideoFileHdr


class VideoFile(UniversalBaseModel):
    """
    One entry of `POST /video/scan` `files`.
    """

    file_id: typing_extensions.Annotated[str, FieldMetadata(alias="fileId"), pydantic.Field(alias="fileId")]
    parsed: ParsedFilename
    path: str
    size_bytes: typing_extensions.Annotated[int, FieldMetadata(alias="sizeBytes"), pydantic.Field(alias="sizeBytes")]
    mtime: dt.datetime
    container: typing.Optional[str] = None
    video_codec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoCodec"), pydantic.Field(alias="videoCodec")
    ] = None
    audio_codec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="audioCodec"), pydantic.Field(alias="audioCodec")
    ] = None
    width: typing.Optional[int] = None
    height: typing.Optional[int] = None
    duration_sec: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ] = None
    bitrate_kbps: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bitrateKbps"), pydantic.Field(alias="bitrateKbps")
    ] = None
    hdr: typing.Optional[VideoFileHdr] = None
    audio_tracks: typing_extensions.Annotated[
        typing.List[AudioTrack], FieldMetadata(alias="audioTracks"), pydantic.Field(alias="audioTracks")
    ]
    subtitle_tracks: typing_extensions.Annotated[
        typing.List[SubtitleTrack], FieldMetadata(alias="subtitleTracks"), pydantic.Field(alias="subtitleTracks")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
