

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_encoded_thumbnail import DrishtiVesperEncodedThumbnail
from .drishti_vesper_thumbnail_quality_score import DrishtiVesperThumbnailQualityScore
from .drishti_vesper_thumbnail_thumbnailer_model_version import DrishtiVesperThumbnailThumbnailerModelVersion
from .drishti_vesper_thumbnail_type import DrishtiVesperThumbnailType
from .drishti_vesper_user_report_user_reported_thumbnail import DrishtiVesperUserReportUserReportedThumbnail


class DrishtiVesperThumbnail(UniversalBaseModel):
    """
    The attributes of a video thumbnail.
    """

    dense_features: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="denseFeatures"),
        pydantic.Field(alias="denseFeatures", description="Thumbnail dense features"),
    ] = None
    """
    Thumbnail dense features
    """

    encoded_image_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedImageString"),
        pydantic.Field(
            alias="encodedImageString",
            description="Thumbnail image as an encoded image. Deprecated, use encoded_thumbnails instead.",
        ),
    ] = None
    """
    Thumbnail image as an encoded image. Deprecated, use encoded_thumbnails instead.
    """

    encoded_image_string_small: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedImageStringSmall"),
        pydantic.Field(
            alias="encodedImageStringSmall",
            description="Thumbnail image as an encoded image with smaller resolution. Deprecated, use encoded_thumbnails instead.",
        ),
    ] = None
    """
    Thumbnail image as an encoded image with smaller resolution. Deprecated, use encoded_thumbnails instead.
    """

    encoded_thumbnails: typing_extensions.Annotated[
        typing.Optional[typing.List[DrishtiVesperEncodedThumbnail]],
        FieldMetadata(alias="encodedThumbnails"),
        pydantic.Field(alias="encodedThumbnails", description="Encoded thumbnail images."),
    ] = None
    """
    Encoded thumbnail images.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Thumbnail id.
    """

    ocr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ocrText"),
        pydantic.Field(alias="ocrText", description="Text in video thumbnails that was detected by OCR."),
    ] = None
    """
    Text in video thumbnails that was detected by OCR.
    """

    quality_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[DrishtiVesperThumbnailQualityScore]],
        FieldMetadata(alias="qualityScores"),
        pydantic.Field(alias="qualityScores", description="Thumbnail quality scores."),
    ] = None
    """
    Thumbnail quality scores.
    """

    should_update_default_thumbnail: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shouldUpdateDefaultThumbnail"),
        pydantic.Field(
            alias="shouldUpdateDefaultThumbnail", description="If true, this thumbnail should update default thumbnail."
        ),
    ] = None
    """
    If true, this thumbnail should update default thumbnail.
    """

    thumbnailer_model_version: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperThumbnailThumbnailerModelVersion],
        FieldMetadata(alias="thumbnailerModelVersion"),
        pydantic.Field(alias="thumbnailerModelVersion", description="Thumbnailer Version."),
    ] = None
    """
    Thumbnailer Version.
    """

    timestamp_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timestampMs"),
        pydantic.Field(alias="timestampMs", description="Thumbnail timestamp in milliseconds."),
    ] = None
    """
    Thumbnail timestamp in milliseconds.
    """

    type: typing.Optional[DrishtiVesperThumbnailType] = pydantic.Field(default=None)
    """
    Thumbnail type.
    """

    user_reported_thumbnail: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperUserReportUserReportedThumbnail],
        FieldMetadata(alias="userReportedThumbnail"),
        pydantic.Field(alias="userReportedThumbnail"),
    ] = None
    user_reported_thumbnails: typing_extensions.Annotated[
        typing.Optional[typing.List[DrishtiVesperUserReportUserReportedThumbnail]],
        FieldMetadata(alias="userReportedThumbnails"),
        pydantic.Field(alias="userReportedThumbnails", description="All user reported thumbnails of interest."),
    ] = None
    """
    All user reported thumbnails of interest.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    Thumbnail version, i.e., the unix time in seconds when the thumbnail was created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
