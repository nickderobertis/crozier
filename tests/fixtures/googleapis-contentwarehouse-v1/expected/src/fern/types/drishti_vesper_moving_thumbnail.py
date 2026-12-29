

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_moving_thumbnail_moving_thumbnailer_version import (
    DrishtiVesperMovingThumbnailMovingThumbnailerVersion,
)
from .drishti_vesper_moving_thumbnail_name import DrishtiVesperMovingThumbnailName
from .drishti_vesper_moving_thumbnail_score_components import DrishtiVesperMovingThumbnailScoreComponents
from .drishti_vesper_moving_thumbnail_type import DrishtiVesperMovingThumbnailType
from .drishti_vesper_thumbnail import DrishtiVesperThumbnail


class DrishtiVesperMovingThumbnail(UniversalBaseModel):
    """
    LINT: LEGACY_NAMES MovingThumbnail is defined as a short video clip that represents the whole video content. Next id: 17.
    """

    begin_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginTimestampMs"),
        pydantic.Field(alias="beginTimestampMs", description="The begin timestamp in milliseconds."),
    ] = None
    """
    The begin timestamp in milliseconds.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="durationMs"),
        pydantic.Field(
            alias="durationMs",
            description="The duration of the moving thumbnail in milliseconds. Note that the duration may not be the difference between begin_timestamp_ms and end_timestamp_ms, esp when the moving thumbnail covers multiple clips from the video.",
        ),
    ] = None
    """
    The duration of the moving thumbnail in milliseconds. Note that the duration may not be the difference between begin_timestamp_ms and end_timestamp_ms, esp when the moving thumbnail covers multiple clips from the video.
    """

    encoded_gif_animation: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="encodedGifAnimation"), pydantic.Field(alias="encodedGifAnimation")
    ] = None
    encoded_video_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedVideoString"),
        pydantic.Field(alias="encodedVideoString", description="The encoded video string."),
    ] = None
    """
    The encoded video string.
    """

    encoded_webp_animation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedWebpAnimation"),
        pydantic.Field(alias="encodedWebpAnimation", description="The encoded WebP animation."),
    ] = None
    """
    The encoded WebP animation.
    """

    end_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endTimestampMs"),
        pydantic.Field(alias="endTimestampMs", description="The end timestamp in milliseconds."),
    ] = None
    """
    The end timestamp in milliseconds.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Pixel height of the moving thumbnail.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    MovingThumbnail id (e.g., the video id).
    """

    moving_thumbnailer_version: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperMovingThumbnailMovingThumbnailerVersion],
        FieldMetadata(alias="movingThumbnailerVersion"),
        pydantic.Field(
            alias="movingThumbnailerVersion",
            description="If set, this is the algorithm version used to generate this moving thumbnail.",
        ),
    ] = None
    """
    If set, this is the algorithm version used to generate this moving thumbnail.
    """

    name: typing.Optional[DrishtiVesperMovingThumbnailName] = pydantic.Field(default=None)
    """
    MovingThumbnail name.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The score of the moving thumbnail.
    """

    score_components: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperMovingThumbnailScoreComponents],
        FieldMetadata(alias="scoreComponents"),
        pydantic.Field(alias="scoreComponents"),
    ] = None
    thumbnails: typing.Optional[typing.List[DrishtiVesperThumbnail]] = pydantic.Field(default=None)
    """
    A set of single frame thumbnails in the MovingThumbnail.
    """

    type: typing.Optional[DrishtiVesperMovingThumbnailType] = pydantic.Field(default=None)
    """
    MovingThumbnail type.
    """

    webp_quality_level: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="webpQualityLevel"),
        pydantic.Field(
            alias="webpQualityLevel",
            description="The actual quality of the Webp animation. Note this value may not be equal to the quality value requested in the animation creator's options. This is because other requirements, such as the max file size, may force the creator to lower the actual quality value.",
        ),
    ] = None
    """
    The actual quality of the Webp animation. Note this value may not be equal to the quality value requested in the animation creator's options. This is because other requirements, such as the max file size, may force the creator to lower the actual quality value.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Pixel width of the moving thumbnail.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
