

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_media_overview_video_overview_aspect_ratio import VideoMediaOverviewVideoOverviewAspectRatio
from .video_media_overview_video_overview_color_dynamic_range import VideoMediaOverviewVideoOverviewColorDynamicRange
from .video_media_overview_video_overview_resolution import VideoMediaOverviewVideoOverviewResolution


class VideoMediaOverviewVideoOverview(UniversalBaseModel):
    """
    Video stream description with no PII.
    """

    aspect_ratio: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewVideoOverviewAspectRatio],
        FieldMetadata(alias="aspectRatio"),
        pydantic.Field(alias="aspectRatio"),
    ] = None
    average_fps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageFps"),
        pydantic.Field(
            alias="averageFps",
            description="Prefer average_fps to match the logic used in transcoder for format profile frame rate checks. First added for Photos, see b/165839654.",
        ),
    ] = None
    """
    Prefer average_fps to match the logic used in transcoder for format profile frame rate checks. First added for Photos, see b/165839654.
    """

    codec_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="codecId"), pydantic.Field(alias="codecId")
    ] = None
    color_dynamic_range: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewVideoOverviewColorDynamicRange],
        FieldMetadata(alias="colorDynamicRange"),
        pydantic.Field(alias="colorDynamicRange"),
    ] = None
    fps: typing.Optional[float] = None
    height: typing.Optional[int] = None
    resolution: typing.Optional[VideoMediaOverviewVideoOverviewResolution] = None
    rounded_up_original_duration_sec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="roundedUpOriginalDurationSec"),
        pydantic.Field(
            alias="roundedUpOriginalDurationSec",
            description="Approximate video length. Data is rounded up to the next second, to avoid being PII. (Long ago, YTFE set a precedent of rounding up durations, rather than rounding to the closest second.) This value is derived from metadata in the source video, and often differs from the actual duration of any given transcode. In videos without valid timestamps, this value is not calculable, and is reported as zero. Prefer the value from MediaInfo::VideoStream over this value, which was added to resolve b/202864365.",
        ),
    ] = None
    """
    Approximate video length. Data is rounded up to the next second, to avoid being PII. (Long ago, YTFE set a precedent of rounding up durations, rather than rounding to the closest second.) This value is derived from metadata in the source video, and often differs from the actual duration of any given transcode. In videos without valid timestamps, this value is not calculable, and is reported as zero. Prefer the value from MediaInfo::VideoStream over this value, which was added to resolve b/202864365.
    """

    video_has_closed_captions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasClosedCaptions"),
        pydantic.Field(alias="videoHasClosedCaptions"),
    ] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
