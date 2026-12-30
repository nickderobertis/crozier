

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_file_spherical_metadata_cropped_area import VideoFileSphericalMetadataCroppedArea
from .video_file_spherical_metadata_cubemap_projection import VideoFileSphericalMetadataCubemapProjection
from .video_file_spherical_metadata_equirect_projection import VideoFileSphericalMetadataEquirectProjection
from .video_file_spherical_metadata_fov_bounds import VideoFileSphericalMetadataFovBounds
from .video_file_spherical_metadata_mesh_projection import VideoFileSphericalMetadataMeshProjection
from .video_file_spherical_metadata_pose import VideoFileSphericalMetadataPose
from .video_file_spherical_metadata_stereo_mode import VideoFileSphericalMetadataStereoMode
from .video_file_spherical_metadata_view_direction import VideoFileSphericalMetadataViewDirection


class VideoFileSphericalMetadata(UniversalBaseModel):
    """
    Globally allowed spherical meta data.
    """

    clamped_optimal_fov_bounds: typing_extensions.Annotated[
        typing.Optional[VideoFileSphericalMetadataFovBounds],
        FieldMetadata(alias="clampedOptimalFovBounds"),
        pydantic.Field(
            alias="clampedOptimalFovBounds",
            description="Like above, but with high-pass motion filtering applied and yaw rotation limited to +/- 15-degrees",
        ),
    ] = None
    """
    Like above, but with high-pass motion filtering applied and yaw rotation limited to +/- 15-degrees
    """

    cubemap: typing.Optional[VideoFileSphericalMetadataCubemapProjection] = None
    deprecated_cropped_area: typing_extensions.Annotated[
        typing.Optional[VideoFileSphericalMetadataCroppedArea],
        FieldMetadata(alias="deprecatedCroppedArea"),
        pydantic.Field(alias="deprecatedCroppedArea"),
    ] = None
    deprecated_initial_view: typing_extensions.Annotated[
        typing.Optional[VideoFileSphericalMetadataViewDirection],
        FieldMetadata(alias="deprecatedInitialView"),
        pydantic.Field(
            alias="deprecatedInitialView",
            description="InitialView is from v1 spec, and is more or less equivalent to Pose from v2 spec. Therefore, InitialView found in xml metadata would populate the pose field in this proto.",
        ),
    ] = None
    """
    InitialView is from v1 spec, and is more or less equivalent to Pose from v2 spec. Therefore, InitialView found in xml metadata would populate the pose field in this proto.
    """

    equirect: typing.Optional[VideoFileSphericalMetadataEquirectProjection] = None
    full_pano_height_pixels: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fullPanoHeightPixels"), pydantic.Field(alias="fullPanoHeightPixels")
    ] = None
    full_pano_width_pixels: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fullPanoWidthPixels"),
        pydantic.Field(alias="fullPanoWidthPixels", description="Dimensions of the full video frame."),
    ] = None
    """
    Dimensions of the full video frame.
    """

    mesh: typing.Optional[VideoFileSphericalMetadataMeshProjection] = None
    metadata_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metadataSource"),
        pydantic.Field(alias="metadataSource", description="Metadata source v2(svhd)"),
    ] = None
    """
    Metadata source v2(svhd)
    """

    optimal_fov_bounds: typing_extensions.Annotated[
        typing.Optional[VideoFileSphericalMetadataFovBounds],
        FieldMetadata(alias="optimalFovBounds"),
        pydantic.Field(
            alias="optimalFovBounds",
            description="If video contains Wally-sanitized mesh and camera motion metadata (see go/wally-format ), this contains the optimal FOV (smallest FOV that encompass all combinations of input mesh FOV and rotations). This field will only be present if full FfmpegAnalyze is performed.",
        ),
    ] = None
    """
    If video contains Wally-sanitized mesh and camera motion metadata (see go/wally-format ), this contains the optimal FOV (smallest FOV that encompass all combinations of input mesh FOV and rotations). This field will only be present if full FfmpegAnalyze is performed.
    """

    pose: typing.Optional[VideoFileSphericalMetadataPose] = None
    projection_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="projectionType"),
        pydantic.Field(
            alias="projectionType",
            description='Mapping type used to map the sphere to the rectangular video E.g., "equirectangular", http://en.wikipedia.org/wiki/Equirectangular_projection This is kept as string so that we can retain values that are unknown to us.',
        ),
    ] = None
    """
    Mapping type used to map the sphere to the rectangular video E.g., "equirectangular", http://en.wikipedia.org/wiki/Equirectangular_projection This is kept as string so that we can retain values that are unknown to us.
    """

    source_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sourceCount"),
        pydantic.Field(alias="sourceCount", description="The number of camera sources used to generate this video."),
    ] = None
    """
    The number of camera sources used to generate this video.
    """

    spherical: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the video is spherical or not.
    """

    stereo_mode: typing_extensions.Annotated[
        typing.Optional[VideoFileSphericalMetadataStereoMode],
        FieldMetadata(alias="stereoMode"),
        pydantic.Field(alias="stereoMode", description="The stereo mode."),
    ] = None
    """
    The stereo mode.
    """

    stitched: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the video has already been stitched.
    """

    stitching_software: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stitchingSoftware"),
        pydantic.Field(alias="stitchingSoftware", description="The stitching software."),
    ] = None
    """
    The stitching software.
    """

    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Epoch Timestamp of when the first frame in the video was recorded
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
