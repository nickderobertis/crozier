

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReconstructionOptions(UniversalBaseModel):
    random_seed: typing.Optional[int] = pydantic.Field(default=None)
    """
    Random seed to use (for deterministic behavior).
    """

    single_threaded: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, run reconstruction in single-threaded mode (for deterministic behavior).
    """

    neighbors_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    How many pose-nearest neighbors to consider when generating image pairs. Use -1 for exhaustive matching (all pairs). If None, a sensible default is used (currently 12). Smaller values reduce weak overlaps and speed up matching at the cost of some coverage.
    """

    rotation_threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    Rotation angle threshold (degrees) for considering two images as neighbors when generating image pairs. Smaller values reduce weak overlaps and speed up matching at the cost of some coverage.
    """

    lightglue_batch_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Batch size to use when running LightGlue for feature matching. Larger batch sizes can improve GPU utilization but require more memory.
    """

    ransac_max_error: typing.Optional[float] = pydantic.Field(default=None)
    """
    Two-view RANSAC inlier threshold (pixels) used by verify_matches(). Lower = stricter inlier test; removes borderline correspondences before SfM.
    """

    ransac_min_inlier_ratio: typing.Optional[float] = pydantic.Field(default=None)
    """
    Two-view RANSAC minimum inlier ratio to accept the model. Higher = reject more weak pairs; typically 0.10–0.20 for stricter matching.
    """

    use_prior_position: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, use position priors during registration. This leverages PosePrior(position=...) written into the database to guide image registration.
    """

    rig_verification: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, perform rig-based verification during feature matching and two-view geometry verification. Requires images to be tagged with rig/camera IDs.
    """

    triangulation_minimum_angle: typing.Optional[float] = pydantic.Field(default=None)
    """
    Minimum triangulation angle (degrees). Applied at creation time (triangulation.min_angle) and again during mapper filtering (mapper.filter_min_tri_angle). Raising it removes low-parallax points.
    """

    triangulation_complete_max_reprojection_error: typing.Optional[float] = pydantic.Field(default=None)
    """
    Triangulation-time gate (pixels) for COMPLETING tracks into new 3D points (triangulation.complete_max_reproj_error). Lower → fewer borderline new points.
    """

    triangulation_merge_max_reprojection_error: typing.Optional[float] = pydantic.Field(default=None)
    """
    Triangulation-time gate (pixels) for MERGING near-duplicate 3D points (triangulation.merge_max_reproj_error). Lower → fewer merges; higher → more aggressive deduplication.
    """

    mapper_filter_max_reprojection_error: typing.Optional[float] = pydantic.Field(default=None)
    """
    Mapper-level **post-BA outlier** threshold (pixels) (mapper.filter_max_reproj_error). Points exceeding this after local/global BA are culled. This is NOT a triangulation accept threshold.
    """

    bundle_adjustment_refine_sensor_from_rig: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, refine per-camera extrinsics within the rig during BA (ba_refine_sensor_from_rig). Useful when rig calibration is approximate.
    """

    bundle_adjustment_refine_focal_length: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, refine the camera focal length during BA (ba_refine_focal_length).
    """

    bundle_adjustment_refine_principal_point: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, refine the camera principal point during BA (ba_refine_principal_point).
    """

    bundle_adjustment_refine_additional_params: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, refine model-specific additional parameters during BA (ba_refine_extra_params), e.g., radial/tangential distortion where applicable.
    """

    compression_opq_number_of_subvectors: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of subvectors for OPQ compression.
    """

    compression_opq_number_of_bits_per_subvector: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of bits per subvector for OPQ compression.
    """

    compression_opq_number_of_training_iterations: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of training iterations for OPQ compression.
    """

    pose_prior_position_sigma_m: typing.Optional[float] = pydantic.Field(default=None)
    """
    Standard deviation (meters) for position priors when writing PosePrior to the database. Smaller values = stronger priors.
    """

    max_keypoints_per_image: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of ALIKED keypoints to retain per image (acts as a safety cap in threshold mode). If None, a sensible default is used.
    """

    held_out_frame_timestamps: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Frame timestamps (Unix milliseconds, matching the first column of each rig's frames.csv) to exclude from this reconstruction. Held-out frames never enter the rig's frame_poses, so their images are skipped during feature extraction, pair generation, and SfM. Used by calibration to build a map without specific frames so those frames can later be localized as held-out queries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
