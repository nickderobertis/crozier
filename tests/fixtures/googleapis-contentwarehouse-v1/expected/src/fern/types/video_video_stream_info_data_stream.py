

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_video_stream_info_data_stream_codec_id import VideoVideoStreamInfoDataStreamCodecId


class VideoVideoStreamInfoDataStream(UniversalBaseModel):
    """
    Data streams refer to additional data separate from audio and video streams For example: camera motion metadata (see http://go/wally-format) Available tags: 4+
    """

    codec_fourcc: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="codecFourcc"), pydantic.Field(alias="codecFourcc")
    ] = None
    codec_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoDataStreamCodecId],
        FieldMetadata(alias="codecId"),
        pydantic.Field(alias="codecId", description="Codec information"),
    ] = None
    """
    Codec information
    """

    stream_codec_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="streamCodecTag"), pydantic.Field(alias="streamCodecTag")
    ] = None
    stream_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streamIndex"),
        pydantic.Field(alias="streamIndex", description="Index of the stream in the file"),
    ] = None
    """
    Index of the stream in the file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
