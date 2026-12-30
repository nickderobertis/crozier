

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .blobstore_blob_ref import BlobstoreBlobRef
from .video_pipeline_viper_thumbnailer_column_data_frame_type_generated import (
    VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated,
)
from .video_pipeline_viper_thumbnailer_column_data_rerun_status import (
    VideoPipelineViperThumbnailerColumnDataRerunStatus,
)
from .video_thumbnails_frame_file_list import VideoThumbnailsFrameFileList


class VideoPipelineViperThumbnailerColumnData(UniversalBaseModel):
    frame_blob_refs: typing_extensions.Annotated[
        typing.Optional[typing.List[BlobstoreBlobRef]],
        FieldMetadata(alias="frameBlobRefs"),
        pydantic.Field(
            alias="frameBlobRefs",
            description="The blobRef where the representative frame is stored. This is repeated in order to support multiple thumbnails in the future.",
        ),
    ] = None
    """
    The blobRef where the representative frame is stored. This is repeated in order to support multiple thumbnails in the future.
    """

    frame_file_list: typing_extensions.Annotated[
        typing.Optional[VideoThumbnailsFrameFileList],
        FieldMetadata(alias="frameFileList"),
        pydantic.Field(
            alias="frameFileList", description="Video frame files (based on file_dir_to_save_frames parameter)"
        ),
    ] = None
    """
    Video frame files (based on file_dir_to_save_frames parameter)
    """

    frame_type_generated: typing_extensions.Annotated[
        typing.Optional[VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated],
        FieldMetadata(alias="frameTypeGenerated"),
        pydantic.Field(alias="frameTypeGenerated", description="Frame type generated (VR/360/3D/default)."),
    ] = None
    """
    Frame type generated (VR/360/3D/default).
    """

    generated_from_drishti_thumbnailer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="generatedFromDrishtiThumbnailer"),
        pydantic.Field(
            alias="generatedFromDrishtiThumbnailer",
            description="True if the thumbnails are generated from drishti_thumbnailer.",
        ),
    ] = None
    """
    True if the thumbnails are generated from drishti_thumbnailer.
    """

    high_res_preview_thumbnail_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="highResPreviewThumbnailGenerated"),
        pydantic.Field(alias="highResPreviewThumbnailGenerated"),
    ] = None
    hq720generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hq720Generated"),
        pydantic.Field(
            alias="hq720Generated",
            description="hq720.jpg is a 1280x720 pixel image generated only when the input video resolution is 1280x720 or higher.",
        ),
    ] = None
    """
    hq720.jpg is a 1280x720 pixel image generated only when the input video resolution is 1280x720 or higher.
    """

    hqdefault_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hqdefaultGenerated"),
        pydantic.Field(
            alias="hqdefaultGenerated",
            description="The flags below indicate whether certain optional thumbnail images were generated. hqdefault.jpg is a 480x360 pixel high quality image which should normally be always generated.",
        ),
    ] = None
    """
    The flags below indicate whether certain optional thumbnail images were generated. hqdefault.jpg is a 480x360 pixel high quality image which should normally be always generated.
    """

    hvc_backup_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hvcBackupGenerated"),
        pydantic.Field(alias="hvcBackupGenerated", description="True if a set of backup HVC thumbnails is generated."),
    ] = None
    """
    True if a set of backup HVC thumbnails is generated.
    """

    improved_vertical_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="improvedVerticalGenerated"),
        pydantic.Field(
            alias="improvedVerticalGenerated",
            description="True if the thumbnails are generated with background crop and scrim.",
        ),
    ] = None
    """
    True if the thumbnails are generated with background crop and scrim.
    """

    maxresdefault_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="maxresdefaultGenerated"),
        pydantic.Field(
            alias="maxresdefaultGenerated",
            description="maxresdefault.jpg is an image of the same resolution as the input video. It is generated only when the input video is significantly higher-resolution than 640x480.",
        ),
    ] = None
    """
    maxresdefault.jpg is an image of the same resolution as the input video. It is generated only when the input video is significantly higher-resolution than 640x480.
    """

    maxresdefault_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxresdefaultHeight"),
        pydantic.Field(alias="maxresdefaultHeight", description="Height of the generated maxresdefault thumbnail."),
    ] = None
    """
    Height of the generated maxresdefault thumbnail.
    """

    maxresdefault_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxresdefaultWidth"),
        pydantic.Field(alias="maxresdefaultWidth", description="Width of the generated maxresdefault thumbnail."),
    ] = None
    """
    Width of the generated maxresdefault thumbnail.
    """

    moving_thumbnail_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="movingThumbnailGenerated"),
        pydantic.Field(alias="movingThumbnailGenerated", description="True if moving thumbnails are generated."),
    ] = None
    """
    True if moving thumbnails are generated.
    """

    private_thumbnails_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="privateThumbnailsGenerated"),
        pydantic.Field(
            alias="privateThumbnailsGenerated",
            description="True if private thumbnails were generated and stored in the thumbnail database.",
        ),
    ] = None
    """
    True if private thumbnails were generated and stored in the thumbnail database.
    """

    public_thumbnails_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="publicThumbnailsGenerated"),
        pydantic.Field(
            alias="publicThumbnailsGenerated",
            description="True if public thumbnails were generated and stored in the thumbnail database.",
        ),
    ] = None
    """
    True if public thumbnails were generated and stored in the thumbnail database.
    """

    rerun_status: typing_extensions.Annotated[
        typing.Optional[VideoPipelineViperThumbnailerColumnDataRerunStatus],
        FieldMetadata(alias="rerunStatus"),
        pydantic.Field(alias="rerunStatus", description="Analysis result of running the rerun thumbnailer"),
    ] = None
    """
    Analysis result of running the rerun thumbnailer
    """

    sddefault_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sddefaultGenerated"),
        pydantic.Field(
            alias="sddefaultGenerated",
            description="sddefault.jpg is a 640x480 pixel image generated only when the input video resolution is 640x480 or higher.",
        ),
    ] = None
    """
    sddefault.jpg is a 640x480 pixel image generated only when the input video resolution is 640x480 or higher.
    """

    storyboard_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="storyboardGenerated"),
        pydantic.Field(
            alias="storyboardGenerated",
            description="This flag indicates if storyboard mosaic images were generated and stored in the thumbnail database.",
        ),
    ] = None
    """
    This flag indicates if storyboard mosaic images were generated and stored in the thumbnail database.
    """

    storyboard_num_levels: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storyboardNumLevels"),
        pydantic.Field(
            alias="storyboardNumLevels", description="Number of levels of storyboard generated (0 if policy default)."
        ),
    ] = None
    """
    Number of levels of storyboard generated (0 if policy default).
    """

    storyboard_policy: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storyboardPolicy"),
        pydantic.Field(
            alias="storyboardPolicy",
            description="Policy number that governed the storyboard generation. If zero, no policy was used and the storyboard format is not fully specified by the parameters contained in this message.",
        ),
    ] = None
    """
    Policy number that governed the storyboard generation. If zero, no policy was used and the storyboard format is not fully specified by the parameters contained in this message.
    """

    storyboard_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storyboardVersion"),
        pydantic.Field(alias="storyboardVersion", description="Version of the storyboard."),
    ] = None
    """
    Version of the storyboard.
    """

    storyboard_video_duration_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storyboardVideoDurationMs"),
        pydantic.Field(alias="storyboardVideoDurationMs", description="Video duration of the video."),
    ] = None
    """
    Video duration of the video.
    """

    storyboard_video_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storyboardVideoHeight"),
        pydantic.Field(alias="storyboardVideoHeight", description="Height of the video that was storyboarded."),
    ] = None
    """
    Height of the video that was storyboarded.
    """

    storyboard_video_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="storyboardVideoWidth"),
        pydantic.Field(alias="storyboardVideoWidth", description="Width of the video that was storyboarded."),
    ] = None
    """
    Width of the video that was storyboarded.
    """

    webp_generated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="webpGenerated"),
        pydantic.Field(
            alias="webpGenerated",
            description="This flag indicates if images in WebP format were created and stored in the thumbnail database.",
        ),
    ] = None
    """
    This flag indicates if images in WebP format were created and stored in the thumbnail database.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
