

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_clip_info import VideoClipInfo
from .video_video_geo_location import VideoVideoGeoLocation


class VideoVideoClipInfo(UniversalBaseModel):
    """
    VideoClipInfo : meta information extracted from video file Next id: 26
    """

    artist: typing.Optional[str] = pydantic.Field(default=None)
    """
    Lists the artist of the original subject of the file.
    """

    audio_vendor_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioVendorId"),
        pydantic.Field(alias="audioVendorId", description="Audio vendor ID"),
    ] = None
    """
    Audio vendor ID
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    Different containers use different video clip info. The following fields include info from popular formats: AVI, MOV, and WMV.
    """

    comment: typing.Optional[str] = None
    commissioned: typing.Optional[str] = pydantic.Field(default=None)
    """
    Lists the name of the person or organization that commissioned the subject of the file.
    """

    copyright: typing.Optional[str] = pydantic.Field(default=None)
    """
    Records the copyright information for the file.
    """

    digitization_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="digitizationTime"), pydantic.Field(alias="digitizationTime")
    ] = None
    director: typing.Optional[str] = None
    engineer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The engineer who worked on the file.
    """

    geolocation: typing.Optional[VideoVideoGeoLocation] = pydantic.Field(default=None)
    """
    Optional geo-location information in WGS 84.
    """

    info: typing.Optional[str] = None
    keywords: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provides a list of keywords that refer to the file or subject of the file.
    """

    make: typing.Optional[str] = pydantic.Field(default=None)
    """
    The camera make such as Apple, Samsung etc.
    """

    medium: typing.Optional[str] = pydantic.Field(default=None)
    """
    Describes the original subject of the file.
    """

    metadata: typing.Optional[typing.List[VideoClipInfo]] = pydantic.Field(default=None)
    """
    Container level metadata
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    The camera model such as iPhone7 or Pixel, etc.
    """

    performer: typing.Optional[str] = None
    producer: typing.Optional[str] = None
    requirements: typing.Optional[str] = None
    software: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifies the name of the software packages used to create the file.
    """

    source_provider: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceProvider"),
        pydantic.Field(
            alias="sourceProvider",
            description="Identifies the name of the person or organization who supplied the original subject of the file.",
        ),
    ] = None
    """
    Identifies the name of the person or organization who supplied the original subject of the file.
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    Describes the contents of the file.
    """

    technician: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifies the technician who digitized the subject file.
    """

    title: typing.Optional[str] = None
    video_vendor_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoVendorId"),
        pydantic.Field(alias="videoVendorId", description="Video vendor ID"),
    ] = None
    """
    Video vendor ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
