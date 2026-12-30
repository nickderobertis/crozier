

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_media_overview_aspect_ratio import VideoMediaOverviewAspectRatio
from .video_media_overview_audio_overview import VideoMediaOverviewAudioOverview
from .video_media_overview_authoring_tool import VideoMediaOverviewAuthoringTool
from .video_media_overview_color_dynamic_range import VideoMediaOverviewColorDynamicRange
from .video_media_overview_data_overview import VideoMediaOverviewDataOverview
from .video_media_overview_frame_rate import VideoMediaOverviewFrameRate
from .video_media_overview_media_clip_info_overview import VideoMediaOverviewMediaClipInfoOverview
from .video_media_overview_orientation import VideoMediaOverviewOrientation
from .video_media_overview_origin import VideoMediaOverviewOrigin
from .video_media_overview_projection import VideoMediaOverviewProjection
from .video_media_overview_resolution import VideoMediaOverviewResolution
from .video_media_overview_spatial_audio_mode import VideoMediaOverviewSpatialAudioMode
from .video_media_overview_stereo_mode import VideoMediaOverviewStereoMode
from .video_media_overview_timed_text_overview import VideoMediaOverviewTimedTextOverview
from .video_media_overview_video_overview import VideoMediaOverviewVideoOverview
from .video_media_overview_wally_mesh_type import VideoMediaOverviewWallyMeshType


class VideoMediaOverview(UniversalBaseModel):
    """
    Next ID: 19 IMPORTANT: This file is used in scattered directories, such that it is risky to add values to any enumerated type. (First of all, compilation breaks on switch statements without default clauses.) Run a global tap presubmit: tap_presubmit -p all --train -c before submitting. Also check out the blame layer of previous updates for hints on what other files to changes.
    """

    aspect_ratio: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewAspectRatio],
        FieldMetadata(alias="aspectRatio"),
        pydantic.Field(alias="aspectRatio"),
    ] = None
    audio_overview: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoMediaOverviewAudioOverview]],
        FieldMetadata(alias="audioOverview"),
        pydantic.Field(alias="audioOverview"),
    ] = None
    authoring_tool: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewAuthoringTool],
        FieldMetadata(alias="authoringTool"),
        pydantic.Field(alias="authoringTool"),
    ] = None
    color_dynamic_range: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewColorDynamicRange],
        FieldMetadata(alias="colorDynamicRange"),
        pydantic.Field(alias="colorDynamicRange"),
    ] = None
    creation_time_stamp_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creationTimeStampUsec"),
        pydantic.Field(
            alias="creationTimeStampUsec",
            description="Creation timestamp of this media_info, in Unix timestamp since epoch.",
        ),
    ] = None
    """
    Creation timestamp of this media_info, in Unix timestamp since epoch.
    """

    data_overview: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoMediaOverviewDataOverview]],
        FieldMetadata(alias="dataOverview"),
        pydantic.Field(alias="dataOverview"),
    ] = None
    frame_rate: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewFrameRate],
        FieldMetadata(alias="frameRate"),
        pydantic.Field(alias="frameRate"),
    ] = None
    has_chapters: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasChapters"),
        pydantic.Field(
            alias="hasChapters",
            description="Currently used by originals replacement pipeline to exclude all videos containing chapter info.",
        ),
    ] = None
    """
    Currently used by originals replacement pipeline to exclude all videos containing chapter info.
    """

    media_clip_info_overview: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewMediaClipInfoOverview],
        FieldMetadata(alias="mediaClipInfoOverview"),
        pydantic.Field(alias="mediaClipInfoOverview"),
    ] = None
    orientation: typing.Optional[VideoMediaOverviewOrientation] = pydantic.Field(default=None)
    """
    The orientation is annotated based on the final displayed resolution of the video file. A video will be labelled PORTRAIT whenever the height is greater than the width. The orientation is only labelled UNKNOWN in the case that the video stream had some transformation that was not a rotation in the video stream.
    """

    origin: typing.Optional[VideoMediaOverviewOrigin] = None
    projection: typing.Optional[VideoMediaOverviewProjection] = None
    resolution: typing.Optional[VideoMediaOverviewResolution] = pydantic.Field(default=None)
    """
    The resolution for a video takes into account the displayed video size, and takes into account the orientation. For example: - A 1920x1080 video will have ORIENTATION_LANDSCAPE and RESOLUTION_1080P - A 1080x1920 video will have ORIENTATION_PORTRAIT and RESOLUTION_1080P - A 1080x1080 video will have ORIENTATION_LANDSCAPE and RESOLUTION_1080P
    """

    spatial_audio_mode: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewSpatialAudioMode],
        FieldMetadata(alias="spatialAudioMode"),
        pydantic.Field(alias="spatialAudioMode"),
    ] = None
    stereo_mode: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewStereoMode],
        FieldMetadata(alias="stereoMode"),
        pydantic.Field(alias="stereoMode"),
    ] = None
    timedtext_overview: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoMediaOverviewTimedTextOverview]],
        FieldMetadata(alias="timedtextOverview"),
        pydantic.Field(alias="timedtextOverview"),
    ] = None
    video_overview: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoMediaOverviewVideoOverview]],
        FieldMetadata(alias="videoOverview"),
        pydantic.Field(alias="videoOverview"),
    ] = None
    wally_mesh_type: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewWallyMeshType],
        FieldMetadata(alias="wallyMeshType"),
        pydantic.Field(
            alias="wallyMeshType", description="This only applies when: projection = PROJECTION_PARTIALLY_SPHERICAL"
        ),
    ] = None
    """
    This only applies when: projection = PROJECTION_PARTIALLY_SPHERICAL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
