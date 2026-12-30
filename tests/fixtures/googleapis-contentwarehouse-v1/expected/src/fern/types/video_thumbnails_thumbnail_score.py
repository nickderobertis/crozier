

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_feature_extra import DrishtiFeatureExtra
from .drishti_sparse_feature_data import DrishtiSparseFeatureData
from .video_thumbnails_thumbnail_score_model_version import VideoThumbnailsThumbnailScoreModelVersion
from .video_thumbnails_thumbnail_score_overwrite_reason import VideoThumbnailsThumbnailScoreOverwriteReason
from .video_thumbnails_thumbnail_score_thumbnail_set import VideoThumbnailsThumbnailScoreThumbnailSet
from .video_thumbnails_thumbnail_score_type import VideoThumbnailsThumbnailScoreType


class VideoThumbnailsThumbnailScore(UniversalBaseModel):
    """
    LINT.IfChange Score calculated from a thumbnail. NextID: 16
    """

    checksum: typing.Optional[str] = pydantic.Field(default=None)
    """
    Checksum of the thumbnail bytes used to identify which image the score belongs to. Only filled when thumbnail version is 0.
    """

    color_sampling: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="colorSampling"),
        pydantic.Field(
            alias="colorSampling",
            description="Color sampling score encoded as uint32. Encode/Decode using youtube::color::RgbToUint / UIntToRgb. Field is only relevant for TYPE_COLOR_SAMPLING.",
        ),
    ] = None
    """
    Color sampling score encoded as uint32. Encode/Decode using youtube::color::RgbToUint / UIntToRgb. Field is only relevant for TYPE_COLOR_SAMPLING.
    """

    dense_features: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="denseFeatures"),
        pydantic.Field(alias="denseFeatures", description="Thumbnail dense features."),
    ] = None
    """
    Thumbnail dense features.
    """

    dense_general_extra_features: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureExtra],
        FieldMetadata(alias="denseGeneralExtraFeatures"),
        pydantic.Field(alias="denseGeneralExtraFeatures", description="FeatureExtra extension for dense features."),
    ] = None
    """
    FeatureExtra extension for dense features.
    """

    external_image_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalImageId"),
        pydantic.Field(
            alias="externalImageId",
            description="A unique identifier for the image that is independent of the resolution. The Image ID accompanies the image bytes through its lifecycle, from creation till vanishing. Image ID is not based on image content; it is different than checksum (e.g. two different images with the same bytes may not have the same image ID). This ID is used as a unique identifier for clients such as T&S and classifiers. For more info refer to go/thumbnail-id-ts-ab-testing Note: Image ID's are still in development and are currently not exposed externally (may be done in the future). Please contact yt-thumbnails-core@ before using it. Do not use externally or in logs before contacting yt-thumbnails-core@",
        ),
    ] = None
    """
    A unique identifier for the image that is independent of the resolution. The Image ID accompanies the image bytes through its lifecycle, from creation till vanishing. Image ID is not based on image content; it is different than checksum (e.g. two different images with the same bytes may not have the same image ID). This ID is used as a unique identifier for clients such as T&S and classifiers. For more info refer to go/thumbnail-id-ts-ab-testing Note: Image ID's are still in development and are currently not exposed externally (may be done in the future). Please contact yt-thumbnails-core@ before using it. Do not use externally or in logs before contacting yt-thumbnails-core@
    """

    is_assigned: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAssigned"),
        pydantic.Field(alias="isAssigned", description="If true, score is manually assigned."),
    ] = None
    """
    If true, score is manually assigned.
    """

    is_instant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInstant"),
        pydantic.Field(
            alias="isInstant", description="If true, score will be instantly indexed by YouTube search indexer."
        ),
    ] = None
    """
    If true, score will be instantly indexed by YouTube search indexer.
    """

    model_version: typing_extensions.Annotated[
        typing.Optional[VideoThumbnailsThumbnailScoreModelVersion],
        FieldMetadata(alias="modelVersion"),
        pydantic.Field(alias="modelVersion"),
    ] = None
    overwrite_reason: typing_extensions.Annotated[
        typing.Optional[VideoThumbnailsThumbnailScoreOverwriteReason],
        FieldMetadata(alias="overwriteReason"),
        pydantic.Field(alias="overwriteReason"),
    ] = None
    quantized_features: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="quantizedFeatures"),
        pydantic.Field(
            alias="quantizedFeatures",
            description="Thumbnail quantized dense features, available in TYPE_STARBURST_COMPRESSED",
        ),
    ] = None
    """
    Thumbnail quantized dense features, available in TYPE_STARBURST_COMPRESSED
    """

    score: typing.Optional[float] = None
    sparse_features: typing_extensions.Annotated[
        typing.Optional[DrishtiSparseFeatureData],
        FieldMetadata(alias="sparseFeatures"),
        pydantic.Field(alias="sparseFeatures", description="Thumbnail sparse features, available in TYPE_STARBURST"),
    ] = None
    """
    Thumbnail sparse features, available in TYPE_STARBURST
    """

    thumbnail_set: typing_extensions.Annotated[
        typing.Optional[VideoThumbnailsThumbnailScoreThumbnailSet],
        FieldMetadata(alias="thumbnailSet"),
        pydantic.Field(alias="thumbnailSet"),
    ] = None
    thumbnail_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailVersion"),
        pydantic.Field(
            alias="thumbnailVersion",
            description="Version number of the thumbnail. Should be consistent with the version number in the ytimg_content column family.",
        ),
    ] = None
    """
    Version number of the thumbnail. Should be consistent with the version number in the ytimg_content column family.
    """

    type: typing.Optional[VideoThumbnailsThumbnailScoreType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
