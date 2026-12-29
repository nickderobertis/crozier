

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.axis_convention import AxisConvention
from ..types.capture_session_batch_update import CaptureSessionBatchUpdate
from ..types.capture_session_create import CaptureSessionCreate
from ..types.capture_session_manifest import CaptureSessionManifest
from ..types.capture_session_read import CaptureSessionRead
from ..types.capture_sessions_expanded import CaptureSessionsExpanded
from ..types.create_graph_response import CreateGraphResponse
from ..types.device_type import DeviceType
from ..types.group_batch_create import GroupBatchCreate
from ..types.group_batch_update import GroupBatchUpdate
from ..types.group_create import GroupCreate
from ..types.group_read import GroupRead
from ..types.label_type import LabelType
from ..types.layer_batch_update import LayerBatchUpdate
from ..types.layer_read import LayerRead
from ..types.lease_response import LeaseResponse
from ..types.link_type import LinkType
from ..types.localization_evaluation_read import LocalizationEvaluationRead
from ..types.localization_map_batch_update import LocalizationMapBatchUpdate
from ..types.localization_map_read import LocalizationMapRead
from ..types.map_localization import MapLocalization
from ..types.node_batch_create import NodeBatchCreate
from ..types.node_batch_update import NodeBatchUpdate
from ..types.node_create import NodeCreate
from ..types.node_read import NodeRead
from ..types.pinhole_camera_config import PinholeCameraConfig
from ..types.reconstruction_create import ReconstructionCreate
from ..types.reconstruction_options import ReconstructionOptions
from ..types.reconstruction_read import ReconstructionRead
from ..types.reconstruction_status import ReconstructionStatus
from .raw_client import AsyncRawDefaultClient, RawDefaultClient


OMIT = typing.cast(typing.Any, ...)


class DefaultClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDefaultClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDefaultClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDefaultClient
        """
        return self._raw_client

    def get_capture_sessions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaptureSessionRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaptureSessionRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_sessions()
        """
        _response = self._raw_client.get_capture_sessions(ids=ids, request_options=request_options)
        return _response.data

    def create_capture_session(
        self,
        *,
        device_type: DeviceType,
        data: core.File,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaptureSessionRead:
        """
        Parameters
        ----------
        device_type : DeviceType

        data : core.File
            See core.File for more documentation

        id : typing.Optional[str]

        name : typing.Optional[str]

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionRead
            Document created, URL follows

        Examples
        --------
        from fern import DeviceType, FernApi

        client = FernApi()
        client.default.create_capture_session(
            device_type=DeviceType.AR_FOUNDATION,
        )
        """
        _response = self._raw_client.create_capture_session(
            device_type=device_type,
            data=data,
            id=id,
            name=name,
            recorded_at=recorded_at,
            request_options=request_options,
        )
        return _response.data

    def update_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaptureSessionRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaptureSessionRead]
            Request fulfilled, document follows

        Examples
        --------
        import datetime

        from fern import CaptureSessionBatchUpdate, DeviceType, FernApi

        client = FernApi()
        client.default.update_capture_sessions(
            request=[
                CaptureSessionBatchUpdate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    recorded_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    device_type=DeviceType.AR_FOUNDATION,
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.update_capture_sessions(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    def create_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionCreate],
        overwrite: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaptureSessionRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionCreate]

        overwrite : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaptureSessionRead]
            Document created, URL follows

        Examples
        --------
        import datetime

        from fern import CaptureSessionCreate, DeviceType, FernApi

        client = FernApi()
        client.default.create_capture_sessions(
            request=[
                CaptureSessionCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    recorded_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    device_type=DeviceType.AR_FOUNDATION,
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.create_capture_sessions(
            request=request, overwrite=overwrite, request_options=request_options
        )
        return _response.data

    def get_capture_sessions_expanded(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaptureSessionsExpanded:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionsExpanded
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_sessions_expanded()
        """
        _response = self._raw_client.get_capture_sessions_expanded(request_options=request_options)
        return _response.data

    def get_capture_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaptureSessionRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionRead
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_session(
            id="id",
        )
        """
        _response = self._raw_client.get_capture_session(id, request_options=request_options)
        return _response.data

    def delete_capture_session(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_capture_session(
            id="id",
        )
        """
        _response = self._raw_client.delete_capture_session(id, request_options=request_options)
        return _response.data

    def update_capture_session(
        self,
        id: str,
        *,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        device_type: typing.Optional[DeviceType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaptureSessionRead:
        """
        Parameters
        ----------
        id : str

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        device_type : typing.Optional[DeviceType]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionRead
            Request fulfilled, document follows

        Examples
        --------
        import datetime

        from fern import DeviceType, FernApi

        client = FernApi()
        client.default.update_capture_session(
            id="id",
            recorded_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            device_type=DeviceType.AR_FOUNDATION,
            name="name",
        )
        """
        _response = self._raw_client.update_capture_session(
            id, recorded_at=recorded_at, device_type=device_type, name=name, request_options=request_options
        )
        return _response.data

    def get_capture_session_reconstructions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_session_reconstructions(
            id="id",
        )
        """
        _response = self._raw_client.get_capture_session_reconstructions(id, request_options=request_options)
        return _response.data

    def download_capture_session_tar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Stream Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.download_capture_session_tar(
            id="id",
        )
        """
        with self._raw_client.download_capture_session_tar(id, request_options=request_options) as r:
            yield from r.data

    def get_capture_session_manifest_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Stream Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_session_manifest_file(
            id="id",
        )
        """
        with self._raw_client.get_capture_session_manifest_file(id, request_options=request_options) as r:
            yield from r.data

    def get_capture_session_frames_csv(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Stream Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_session_frames_csv(
            id="id",
        )
        """
        with self._raw_client.get_capture_session_frames_csv(id, request_options=request_options) as r:
            yield from r.data

    def get_capture_session_image(
        self, id: str, frame_timestamp: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        frame_timestamp : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Stream Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_session_image(
            id="id",
            frame_timestamp=1,
        )
        """
        with self._raw_client.get_capture_session_image(id, frame_timestamp, request_options=request_options) as r:
            yield from r.data

    def get_capture_session_rig_config(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaptureSessionManifest:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionManifest
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_capture_session_rig_config(
            id="id",
        )
        """
        _response = self._raw_client.get_capture_session_rig_config(id, request_options=request_options)
        return _response.data

    def request_lease(self, *, request_options: typing.Optional[RequestOptions] = None) -> LeaseResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaseResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.request_lease()
        """
        _response = self._raw_client.request_lease(request_options=request_options)
        return _response.data

    def update_progress(
        self,
        id: str,
        *,
        status: ReconstructionStatus,
        progress_current: typing.Optional[int] = OMIT,
        progress_total: typing.Optional[int] = OMIT,
        progress_attempt: typing.Optional[int] = OMIT,
        error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        status : ReconstructionStatus

        progress_current : typing.Optional[int]

        progress_total : typing.Optional[int]

        progress_attempt : typing.Optional[int]

        error : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, ReconstructionStatus

        client = FernApi()
        client.default.update_progress(
            id="id",
            status=ReconstructionStatus.QUEUED,
            progress_current=0,
            progress_total=6,
            progress_attempt=1,
            error="error",
        )
        """
        _response = self._raw_client.update_progress(
            id,
            status=status,
            progress_current=progress_current,
            progress_total=progress_total,
            progress_attempt=progress_attempt,
            error=error,
            request_options=request_options,
        )
        return _response.data

    def succeed_lease(
        self,
        id: str,
        *,
        total_images: typing.Optional[int] = OMIT,
        registered_images: typing.Optional[int] = OMIT,
        registration_rate: typing.Optional[float] = OMIT,
        num3d_points: typing.Optional[int] = OMIT,
        average_keypoints_per_image: typing.Optional[float] = OMIT,
        reprojection_pixel_error50th_percentile: typing.Optional[float] = OMIT,
        reprojection_pixel_error90th_percentile: typing.Optional[float] = OMIT,
        track_length50th_percentile: typing.Optional[float] = OMIT,
        percent_tracks_with_length_greater_than_or_equal_to3: typing.Optional[float] = OMIT,
        all_verified_matches: typing.Optional[int] = OMIT,
        all_verified_match_rate: typing.Optional[float] = OMIT,
        all_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        all_verified_match_inliers_median: typing.Optional[float] = OMIT,
        stereo_verified_matches: typing.Optional[int] = OMIT,
        stereo_verified_match_rate: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_median: typing.Optional[float] = OMIT,
        same_sensor_verified_matches: typing.Optional[int] = OMIT,
        same_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        cross_sensor_verified_matches: typing.Optional[int] = OMIT,
        cross_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        map_image_count: typing.Optional[int] = OMIT,
        map_point_count: typing.Optional[int] = OMIT,
        map_avg_track_length: typing.Optional[float] = OMIT,
        map_bounding_volume_m3: typing.Optional[float] = OMIT,
        map_viewpoint_diversity: typing.Optional[float] = OMIT,
        truth_alignment_rms_residual_m: typing.Optional[float] = OMIT,
        truth_alignment_max_residual_m: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        total_images : typing.Optional[int]
            Total number of input images considered for this reconstruction run.

        registered_images : typing.Optional[int]
            Number of images successfully registered into the final model.

        registration_rate : typing.Optional[float]
            Registration rate in percent: 100 × (registered_images / total_images). Computed after selecting the best reconstruction (max registered images).

        num3d_points : typing.Optional[int]
            Count of 3D points in the selected 'best' reconstruction.

        average_keypoints_per_image : typing.Optional[float]
            Average number of detected keypoints per image (after ALIKED extraction), computed across all images.

        reprojection_pixel_error50th_percentile : typing.Optional[float]
            Median (50th percentile) reprojection error in pixels across all valid 2D observations in registered images, measured using image.project_point(point3D.xyz) vs. observed 2D keypoint.

        reprojection_pixel_error90th_percentile : typing.Optional[float]
            90th percentile reprojection error in pixels across all valid 2D observations, computed the same way as the median.

        track_length50th_percentile : typing.Optional[float]
            Median (50th percentile) track length across 3D points in the selected model. Track length = number of distinct images observing the point.

        percent_tracks_with_length_greater_than_or_equal_to3 : typing.Optional[float]
            Percentage of 3D points whose track length is ≥ 3 (a common robustness threshold). Computed as 100 × (#points with length≥3 / #points).

        all_verified_matches : typing.Optional[int]
            Total number of verified matches across all image pairs.

        all_verified_match_rate : typing.Optional[float]
            Percentage of verified matches across all image pairs.

        all_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for all verified matches.

        all_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for all verified matches.

        stereo_verified_matches : typing.Optional[int]
            Number of verified matches for stereo pairs (same frame, different sensors).

        stereo_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for stereo pairs.

        stereo_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for stereo pairs.

        stereo_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for stereo pairs.

        same_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for same-sensor pairs (across frames).

        same_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for same-sensor pairs.

        cross_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for cross-sensor pairs (across frames).

        cross_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for cross-sensor pairs.

        map_image_count : typing.Optional[int]
            Number of registered images in the reconstruction.

        map_point_count : typing.Optional[int]
            Number of triangulated 3D points in the reconstruction.

        map_avg_track_length : typing.Optional[float]
            Mean number of image observations per 3D point. Coarse density-of-evidence proxy.

        map_bounding_volume_m3 : typing.Optional[float]
            Convex-hull volume of registered camera centers, in cubic meters. Captures spatial extent; complements image_count which only captures coverage density.

        map_viewpoint_diversity : typing.Optional[float]
            1 - |mean(unit viewing direction)| across registered cameras. Zero when all cameras face the same way; approaches one as viewing directions spread uniformly. Discriminates panoramic sweeps from single-viewpoint maps even when the rest of the metrics agree.

        truth_alignment_rms_residual_m : typing.Optional[float]
            RMS over registered cameras of ||T·c_map - c_truth|| in meters, where T is the rigid Umeyama alignment from map to truth applied during reconstruction. Diagnostic for VIO-truth quality: small (~cm) means the truth poses are internally consistent with the COLMAP geometry; large values indicate VIO drift, scale errors, or other capture-time pose noise that disqualifies the capture from calibration.

        truth_alignment_max_residual_m : typing.Optional[float]
            Maximum over registered cameras of ||T·c_map - c_truth|| in meters. Companion to the RMS field; surfaces single-frame outliers that the RMS would smooth over.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.succeed_lease(
            id="id",
            total_images=0,
            registered_images=6,
            registration_rate=1.4658129805029452,
            num3d_points=5,
            average_keypoints_per_image=5.637376656633329,
            reprojection_pixel_error50th_percentile=2.3021358869347655,
            reprojection_pixel_error90th_percentile=7.061401241503109,
            track_length50th_percentile=9.301444243932576,
            percent_tracks_with_length_greater_than_or_equal_to3=3.616076749251911,
            all_verified_matches=2,
            all_verified_match_rate=4.145608029883936,
            all_verified_match_inliers_mean=7.386281948385884,
            all_verified_match_inliers_median=1.2315135367772556,
            stereo_verified_matches=1,
            stereo_verified_match_rate=1.4894159098541704,
            stereo_verified_match_inliers_mean=6.84685269835264,
            stereo_verified_match_inliers_median=7.457744773683766,
            same_sensor_verified_matches=1,
            same_sensor_verified_match_rate=4.965218492984954,
            same_sensor_verified_match_inliers_mean=5.025004791520295,
            same_sensor_verified_match_inliers_median=9.965781217890562,
            cross_sensor_verified_matches=9,
            cross_sensor_verified_match_rate=6.683562403749608,
            cross_sensor_verified_match_inliers_mean=8.762042012749001,
            cross_sensor_verified_match_inliers_median=9.018348186070783,
            map_image_count=6,
            map_point_count=3,
            map_avg_track_length=6.965117697638846,
            map_bounding_volume_m3=1.284659006116532,
            map_viewpoint_diversity=2.8841621266687802,
            truth_alignment_rms_residual_m=6.778324963048013,
            truth_alignment_max_residual_m=6.878052220127876,
        )
        """
        _response = self._raw_client.succeed_lease(
            id,
            total_images=total_images,
            registered_images=registered_images,
            registration_rate=registration_rate,
            num3d_points=num3d_points,
            average_keypoints_per_image=average_keypoints_per_image,
            reprojection_pixel_error50th_percentile=reprojection_pixel_error50th_percentile,
            reprojection_pixel_error90th_percentile=reprojection_pixel_error90th_percentile,
            track_length50th_percentile=track_length50th_percentile,
            percent_tracks_with_length_greater_than_or_equal_to3=percent_tracks_with_length_greater_than_or_equal_to3,
            all_verified_matches=all_verified_matches,
            all_verified_match_rate=all_verified_match_rate,
            all_verified_match_inliers_mean=all_verified_match_inliers_mean,
            all_verified_match_inliers_median=all_verified_match_inliers_median,
            stereo_verified_matches=stereo_verified_matches,
            stereo_verified_match_rate=stereo_verified_match_rate,
            stereo_verified_match_inliers_mean=stereo_verified_match_inliers_mean,
            stereo_verified_match_inliers_median=stereo_verified_match_inliers_median,
            same_sensor_verified_matches=same_sensor_verified_matches,
            same_sensor_verified_match_rate=same_sensor_verified_match_rate,
            same_sensor_verified_match_inliers_mean=same_sensor_verified_match_inliers_mean,
            same_sensor_verified_match_inliers_median=same_sensor_verified_match_inliers_median,
            cross_sensor_verified_matches=cross_sensor_verified_matches,
            cross_sensor_verified_match_rate=cross_sensor_verified_match_rate,
            cross_sensor_verified_match_inliers_mean=cross_sensor_verified_match_inliers_mean,
            cross_sensor_verified_match_inliers_median=cross_sensor_verified_match_inliers_median,
            map_image_count=map_image_count,
            map_point_count=map_point_count,
            map_avg_track_length=map_avg_track_length,
            map_bounding_volume_m3=map_bounding_volume_m3,
            map_viewpoint_diversity=map_viewpoint_diversity,
            truth_alignment_rms_residual_m=truth_alignment_rms_residual_m,
            truth_alignment_max_residual_m=truth_alignment_max_residual_m,
            request_options=request_options,
        )
        return _response.data

    def fail_lease(self, id: str, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.fail_lease(
            id="id",
            request="string",
        )
        """
        _response = self._raw_client.fail_lease(id, request=request, request_options=request_options)
        return _response.data

    def get_reconstructions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ReconstructionRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        capture_session_ids : typing.Optional[typing.Sequence[str]]
            Optional list of capture session Ids to filter by

        capture_session_name : typing.Optional[str]
            Optional capture session name to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReconstructionRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_reconstructions()
        """
        _response = self._raw_client.get_reconstructions(
            ids=ids,
            capture_session_ids=capture_session_ids,
            capture_session_name=capture_session_name,
            request_options=request_options,
        )
        return _response.data

    def create_reconstruction(
        self,
        *,
        create: ReconstructionCreate,
        options: typing.Optional[ReconstructionOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReconstructionRead:
        """
        Parameters
        ----------
        create : ReconstructionCreate

        options : typing.Optional[ReconstructionOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReconstructionRead
            Document created, URL follows

        Examples
        --------
        from fern import FernApi, ReconstructionCreate, ReconstructionOptions

        client = FernApi()
        client.default.create_reconstruction(
            create=ReconstructionCreate(
                capture_session_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            ),
            options=ReconstructionOptions(
                random_seed=0,
                single_threaded=True,
                neighbors_count=6,
                rotation_threshold=1.4658129805029452,
                lightglue_batch_size=5,
                ransac_max_error=5.637376656633329,
                ransac_min_inlier_ratio=2.3021358869347655,
                use_prior_position=True,
                rig_verification=True,
                triangulation_minimum_angle=7.061401241503109,
                triangulation_complete_max_reprojection_error=9.301444243932576,
                triangulation_merge_max_reprojection_error=3.616076749251911,
                mapper_filter_max_reprojection_error=2.027123023002322,
                bundle_adjustment_refine_sensor_from_rig=True,
                bundle_adjustment_refine_focal_length=True,
                bundle_adjustment_refine_principal_point=True,
                bundle_adjustment_refine_additional_params=True,
                compression_opq_number_of_subvectors=4,
                compression_opq_number_of_bits_per_subvector=7,
                compression_opq_number_of_training_iterations=1,
                pose_prior_position_sigma_m=1.0246457001441578,
                max_keypoints_per_image=1,
                held_out_frame_timestamps=[6, 6],
            ),
        )
        """
        _response = self._raw_client.create_reconstruction(
            create=create, options=options, request_options=request_options
        )
        return _response.data

    def get_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReconstructionRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReconstructionRead
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_reconstruction(
            id="id",
        )
        """
        _response = self._raw_client.get_reconstruction(id, request_options=request_options)
        return _response.data

    def delete_reconstruction(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_reconstruction(
            id="id",
        )
        """
        _response = self._raw_client.delete_reconstruction(id, request_options=request_options)
        return _response.data

    def get_reconstruction_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_reconstruction_localization_map(
            id="id",
        )
        """
        _response = self._raw_client.get_reconstruction_localization_map(id, request_options=request_options)
        return _response.data

    def retry_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReconstructionRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReconstructionRead
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.retry_reconstruction(
            id="id",
        )
        """
        _response = self._raw_client.retry_reconstruction(id, request_options=request_options)
        return _response.data

    def get_reconstruction_points(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Request fulfilled, document follows

        Examples
        --------
        from fern import AxisConvention, FernApi

        client = FernApi()
        client.default.get_reconstruction_points(
            id="id",
            axis_convention=AxisConvention.OPENCV,
        )
        """
        with self._raw_client.get_reconstruction_points(
            id, axis_convention=axis_convention, request_options=request_options
        ) as r:
            yield from r.data

    def get_reconstruction_frame_poses(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Request fulfilled, document follows

        Examples
        --------
        from fern import AxisConvention, FernApi

        client = FernApi()
        client.default.get_reconstruction_frame_poses(
            id="id",
            axis_convention=AxisConvention.OPENCV,
        )
        """
        with self._raw_client.get_reconstruction_frame_poses(
            id, axis_convention=axis_convention, request_options=request_options
        ) as r:
            yield from r.data

    def get_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        reconstruction_ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LocalizationMapRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        reconstruction_ids : typing.Optional[typing.Sequence[str]]
            Optional list of Reconstruction Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalizationMapRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_localization_maps()
        """
        _response = self._raw_client.get_localization_maps(
            ids=ids,
            reconstruction_ids=reconstruction_ids,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            radius=radius,
            request_options=request_options,
        )
        return _response.data

    def create_localization_map(
        self,
        *,
        reconstruction_id: str,
        rotation_y: float,
        position_x: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_z: float,
        rotation_w: float,
        color: int,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalizationMapRead:
        """
        Parameters
        ----------
        reconstruction_id : str

        rotation_y : float

        position_x : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_z : float

        rotation_w : float

        color : int

        id : typing.Optional[str]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationMapRead
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.create_localization_map(
            reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            rotation_y=0.8008281904610115,
            position_x=6.027456183070403,
            position_y=1.4658129805029452,
            position_z=5.962133916683182,
            rotation_x=5.637376656633329,
            rotation_z=2.3021358869347655,
            rotation_w=7.061401241503109,
            color=9,
            active=True,
            lighting=3,
            name="name",
        )
        """
        _response = self._raw_client.create_localization_map(
            reconstruction_id=reconstruction_id,
            rotation_y=rotation_y,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            rotation_x=rotation_x,
            rotation_z=rotation_z,
            rotation_w=rotation_w,
            color=color,
            id=id,
            active=active,
            lighting=lighting,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def delete_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_localization_maps(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_localization_maps(ids=ids, request_options=request_options)
        return _response.data

    def update_localization_maps(
        self,
        *,
        request: typing.Sequence[LocalizationMapBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LocalizationMapRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[LocalizationMapBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalizationMapRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi, LocalizationMapBatchUpdate

        client = FernApi()
        client.default.update_localization_maps(
            request=[
                LocalizationMapBatchUpdate(
                    reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    rotation_y=0.8008281904610115,
                    position_x=6.027456183070403,
                    position_y=1.4658129805029452,
                    position_z=5.962133916683182,
                    rotation_x=5.637376656633329,
                    rotation_z=2.3021358869347655,
                    rotation_w=7.061401241503109,
                    color=9,
                    active=True,
                    lighting=3,
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.update_localization_maps(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    def get_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LocalizationMapRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationMapRead
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_localization_map(
            id="id",
        )
        """
        _response = self._raw_client.get_localization_map(id, request_options=request_options)
        return _response.data

    def delete_localization_map(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_localization_map(
            id="id",
        )
        """
        _response = self._raw_client.delete_localization_map(id, request_options=request_options)
        return _response.data

    def update_localization_map(
        self,
        id: str,
        *,
        reconstruction_id: typing.Optional[str] = OMIT,
        rotation_y: typing.Optional[float] = OMIT,
        position_x: typing.Optional[float] = OMIT,
        position_y: typing.Optional[float] = OMIT,
        position_z: typing.Optional[float] = OMIT,
        rotation_x: typing.Optional[float] = OMIT,
        rotation_z: typing.Optional[float] = OMIT,
        rotation_w: typing.Optional[float] = OMIT,
        color: typing.Optional[int] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalizationMapRead:
        """
        Parameters
        ----------
        id : str

        reconstruction_id : typing.Optional[str]

        rotation_y : typing.Optional[float]

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        rotation_x : typing.Optional[float]

        rotation_z : typing.Optional[float]

        rotation_w : typing.Optional[float]

        color : typing.Optional[int]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationMapRead
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.update_localization_map(
            id="id",
            reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            rotation_y=0.8008281904610115,
            position_x=6.027456183070403,
            position_y=1.4658129805029452,
            position_z=5.962133916683182,
            rotation_x=5.637376656633329,
            rotation_z=2.3021358869347655,
            rotation_w=7.061401241503109,
            color=9,
            active=True,
            lighting=3,
            name="name",
        )
        """
        _response = self._raw_client.update_localization_map(
            id,
            reconstruction_id=reconstruction_id,
            rotation_y=rotation_y,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            rotation_x=rotation_x,
            rotation_z=rotation_z,
            rotation_w=rotation_w,
            color=color,
            active=active,
            lighting=lighting,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def list_localization_evaluations(
        self,
        reconstruction_id: str,
        *,
        pipeline_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LocalizationEvaluationRead]:
        """
        Parameters
        ----------
        reconstruction_id : str

        pipeline_version : typing.Optional[str]
            Optional pipeline_version to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalizationEvaluationRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.list_localization_evaluations(
            reconstruction_id="reconstruction_id",
        )
        """
        _response = self._raw_client.list_localization_evaluations(
            reconstruction_id, pipeline_version=pipeline_version, request_options=request_options
        )
        return _response.data

    def upsert_localization_evaluation(
        self,
        reconstruction_id_path_param: str,
        *,
        reconstruction_id: str,
        ransac_threshold: float,
        frame_timestamp: int,
        inlier_coverage: float,
        query_image_diagonal_px: float,
        reproj_error_median: float,
        inlier_ratio: float,
        retrieval_top_k: int,
        num_inliers: int,
        num_matches: int,
        num_correspondences: int,
        succeeded: bool,
        pipeline_version: str,
        id: typing.Optional[str] = OMIT,
        err_r_deg: typing.Optional[float] = OMIT,
        err_t_m: typing.Optional[float] = OMIT,
        pnp_covariance: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        se3residual: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalizationEvaluationRead:
        """
        Parameters
        ----------
        reconstruction_id_path_param : str

        reconstruction_id : str

        ransac_threshold : float

        frame_timestamp : int

        inlier_coverage : float

        query_image_diagonal_px : float

        reproj_error_median : float

        inlier_ratio : float

        retrieval_top_k : int

        num_inliers : int

        num_matches : int

        num_correspondences : int

        succeeded : bool

        pipeline_version : str

        id : typing.Optional[str]

        err_r_deg : typing.Optional[float]

        err_t_m : typing.Optional[float]

        pnp_covariance : typing.Optional[typing.Sequence[typing.Any]]

        se3residual : typing.Optional[typing.Sequence[typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationEvaluationRead
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.upsert_localization_evaluation(
            reconstruction_id_path_param="reconstruction_id",
            reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            ransac_threshold=0.8008281904610115,
            frame_timestamp=6,
            inlier_coverage=1.4658129805029452,
            query_image_diagonal_px=5.962133916683182,
            reproj_error_median=5.637376656633329,
            inlier_ratio=2.3021358869347655,
            retrieval_top_k=7,
            num_inliers=9,
            num_matches=3,
            num_correspondences=2,
            succeeded=True,
            pipeline_version="pipeline_version",
            err_r_deg=4.145608029883936,
            err_t_m=7.386281948385884,
            pnp_covariance=["", ""],
            se3residual=["", ""],
        )
        """
        _response = self._raw_client.upsert_localization_evaluation(
            reconstruction_id_path_param,
            reconstruction_id=reconstruction_id,
            ransac_threshold=ransac_threshold,
            frame_timestamp=frame_timestamp,
            inlier_coverage=inlier_coverage,
            query_image_diagonal_px=query_image_diagonal_px,
            reproj_error_median=reproj_error_median,
            inlier_ratio=inlier_ratio,
            retrieval_top_k=retrieval_top_k,
            num_inliers=num_inliers,
            num_matches=num_matches,
            num_correspondences=num_correspondences,
            succeeded=succeeded,
            pipeline_version=pipeline_version,
            id=id,
            err_r_deg=err_r_deg,
            err_t_m=err_t_m,
            pnp_covariance=pnp_covariance,
            se3residual=se3residual,
            request_options=request_options,
        )
        return _response.data

    def localize_image(
        self,
        *,
        map_ids: typing.List[str],
        camera_config: PinholeCameraConfig,
        axis_convention: AxisConvention,
        image: core.File,
        retrieval_top_k: typing.Optional[int] = OMIT,
        ransac_threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MapLocalization]:
        """
        Parameters
        ----------
        map_ids : typing.List[str]

        camera_config : PinholeCameraConfig

        axis_convention : AxisConvention

        image : core.File
            See core.File for more documentation

        retrieval_top_k : typing.Optional[int]

        ransac_threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapLocalization]
            Document created, URL follows

        Examples
        --------
        from fern import (
            AxisConvention,
            FernApi,
            PinholeCameraConfig,
            PinholeCameraConfigOrientation,
        )

        client = FernApi()
        client.default.localize_image(
            map_ids=["map_ids"],
            camera_config=PinholeCameraConfig(
                width=9,
                height=3,
                orientation=PinholeCameraConfigOrientation.TOP_LEFT,
                fx=2.027123023002322,
                fy=4.145608029883936,
                cx=7.386281948385884,
                cy=1.2315135367772556,
            ),
            axis_convention=AxisConvention.OPENCV,
        )
        """
        _response = self._raw_client.localize_image(
            map_ids=map_ids,
            camera_config=camera_config,
            axis_convention=axis_convention,
            image=image,
            retrieval_top_k=retrieval_top_k,
            ransac_threshold=ransac_threshold,
            request_options=request_options,
        )
        return _response.data

    def get_localizer_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_localizer_version()
        """
        _response = self._raw_client.get_localizer_version(request_options=request_options)
        return _response.data

    def get_groups(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GroupRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_groups()
        """
        _response = self._raw_client.get_groups(ids=ids, request_options=request_options)
        return _response.data

    def create_group(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GroupRead:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        parent_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GroupRead
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.create_group(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
            parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
        )
        """
        _response = self._raw_client.create_group(
            name=name, id=id, parent_id=parent_id, request_options=request_options
        )
        return _response.data

    def delete_groups(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        cascade: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        cascade : typing.Optional[bool]
            If true, recursively delete children.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_groups(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_groups(ids=ids, cascade=cascade, request_options=request_options)
        return _response.data

    def update_groups(
        self,
        *,
        request: typing.Sequence[GroupBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GroupRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi, GroupBatchUpdate

        client = FernApi()
        client.default.update_groups(
            request=[
                GroupBatchUpdate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    name="name",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                )
            ],
        )
        """
        _response = self._raw_client.update_groups(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    def create_groups_batch(
        self, *, request: typing.Sequence[GroupCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GroupRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupRead]
            Document created, URL follows

        Examples
        --------
        from fern import FernApi, GroupCreate

        client = FernApi()
        client.default.create_groups_batch(
            request=[
                GroupCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    name="name",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                )
            ],
        )
        """
        _response = self._raw_client.create_groups_batch(request=request, request_options=request_options)
        return _response.data

    def get_layers(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LayerRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LayerRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_layers()
        """
        _response = self._raw_client.get_layers(ids=ids, request_options=request_options)
        return _response.data

    def create_layer(
        self, *, name: str, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> LayerRead:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LayerRead
            Document created, URL follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.create_layer(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
        )
        """
        _response = self._raw_client.create_layer(name=name, id=id, request_options=request_options)
        return _response.data

    def delete_layers(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_layers(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_layers(ids=ids, request_options=request_options)
        return _response.data

    def update_layers(
        self,
        *,
        request: typing.Sequence[LayerBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LayerRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[LayerBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LayerRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi, LayerBatchUpdate

        client = FernApi()
        client.default.update_layers(
            request=[
                LayerBatchUpdate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.update_layers(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    def get_nodes(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[NodeRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NodeRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.get_nodes()
        """
        _response = self._raw_client.get_nodes(
            ids=ids,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            radius=radius,
            request_options=request_options,
        )
        return _response.data

    def create_node(
        self,
        *,
        rotation_z: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_y: float,
        rotation_w: float,
        position_x: float,
        link_type: LinkType,
        label_type: LabelType,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        layer_id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        label_width: typing.Optional[float] = OMIT,
        label_height: typing.Optional[float] = OMIT,
        label_scale: typing.Optional[float] = OMIT,
        link: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NodeRead:
        """
        Parameters
        ----------
        rotation_z : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_y : float

        rotation_w : float

        position_x : float

        link_type : LinkType

        label_type : LabelType

        id : typing.Optional[str]

        active : typing.Optional[bool]

        layer_id : typing.Optional[str]

        parent_id : typing.Optional[str]

        label_width : typing.Optional[float]

        label_height : typing.Optional[float]

        label_scale : typing.Optional[float]

        link : typing.Optional[str]

        label : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NodeRead
            Document created, URL follows

        Examples
        --------
        from fern import FernApi, LabelType, LinkType

        client = FernApi()
        client.default.create_node(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            rotation_z=0.8008281904610115,
            position_y=6.027456183070403,
            position_z=1.4658129805029452,
            rotation_x=5.962133916683182,
            rotation_y=5.637376656633329,
            rotation_w=2.3021358869347655,
            position_x=7.061401241503109,
            link_type=LinkType.NONE,
            label_type=LabelType.AUTOMATIC,
            active=True,
            layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            label_width=9.301444243932576,
            label_height=3.616076749251911,
            label_scale=2.027123023002322,
            link="link",
            label="label",
            name="name",
        )
        """
        _response = self._raw_client.create_node(
            rotation_z=rotation_z,
            position_y=position_y,
            position_z=position_z,
            rotation_x=rotation_x,
            rotation_y=rotation_y,
            rotation_w=rotation_w,
            position_x=position_x,
            link_type=link_type,
            label_type=label_type,
            id=id,
            active=active,
            layer_id=layer_id,
            parent_id=parent_id,
            label_width=label_width,
            label_height=label_height,
            label_scale=label_scale,
            link=link,
            label=label,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def delete_nodes(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.delete_nodes(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_nodes(ids=ids, request_options=request_options)
        return _response.data

    def update_nodes(
        self,
        *,
        request: typing.Sequence[NodeBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[NodeRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NodeRead]
            Request fulfilled, document follows

        Examples
        --------
        from fern import FernApi, LabelType, LinkType, NodeBatchUpdate

        client = FernApi()
        client.default.update_nodes(
            request=[
                NodeBatchUpdate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    rotation_z=0.8008281904610115,
                    position_y=6.027456183070403,
                    position_z=1.4658129805029452,
                    rotation_x=5.962133916683182,
                    rotation_y=5.637376656633329,
                    rotation_w=2.3021358869347655,
                    position_x=7.061401241503109,
                    link_type=LinkType.NONE,
                    label_type=LabelType.AUTOMATIC,
                    active=True,
                    layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    label_width=9.301444243932576,
                    label_height=3.616076749251911,
                    label_scale=2.027123023002322,
                    link="link",
                    label="label",
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.update_nodes(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    def create_nodes_batch(
        self, *, request: typing.Sequence[NodeCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[NodeRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NodeRead]
            Document created, URL follows

        Examples
        --------
        from fern import FernApi, LabelType, LinkType, NodeCreate

        client = FernApi()
        client.default.create_nodes_batch(
            request=[
                NodeCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    rotation_z=0.8008281904610115,
                    position_y=6.027456183070403,
                    position_z=1.4658129805029452,
                    rotation_x=5.962133916683182,
                    rotation_y=5.637376656633329,
                    rotation_w=2.3021358869347655,
                    position_x=7.061401241503109,
                    link_type=LinkType.NONE,
                    label_type=LabelType.AUTOMATIC,
                    active=True,
                    layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    label_width=9.301444243932576,
                    label_height=3.616076749251911,
                    label_scale=2.027123023002322,
                    link="link",
                    label="label",
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.create_nodes_batch(request=request, request_options=request_options)
        return _response.data

    def create_graph(
        self,
        *,
        groups: typing.Optional[typing.Sequence[GroupBatchCreate]] = OMIT,
        nodes: typing.Optional[typing.Sequence[NodeBatchCreate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateGraphResponse:
        """
        Parameters
        ----------
        groups : typing.Optional[typing.Sequence[GroupBatchCreate]]

        nodes : typing.Optional[typing.Sequence[NodeBatchCreate]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateGraphResponse
            Document created, URL follows

        Examples
        --------
        from fern import FernApi, GroupBatchCreate, LabelType, LinkType, NodeBatchCreate

        client = FernApi()
        client.default.create_graph(
            groups=[
                GroupBatchCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    name="name",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                ),
                GroupBatchCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    name="name",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                ),
            ],
            nodes=[
                NodeBatchCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    rotation_z=0.8008281904610115,
                    position_y=6.027456183070403,
                    position_z=1.4658129805029452,
                    rotation_x=5.962133916683182,
                    rotation_y=5.637376656633329,
                    rotation_w=2.3021358869347655,
                    position_x=7.061401241503109,
                    link_type=LinkType.NONE,
                    label_type=LabelType.AUTOMATIC,
                    active=True,
                    layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    label_width=9.301444243932576,
                    label_height=3.616076749251911,
                    label_scale=2.027123023002322,
                    link="link",
                    label="label",
                    name="name",
                ),
                NodeBatchCreate(
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    rotation_z=0.8008281904610115,
                    position_y=6.027456183070403,
                    position_z=1.4658129805029452,
                    rotation_x=5.962133916683182,
                    rotation_y=5.637376656633329,
                    rotation_w=2.3021358869347655,
                    position_x=7.061401241503109,
                    link_type=LinkType.NONE,
                    label_type=LabelType.AUTOMATIC,
                    active=True,
                    layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    label_width=9.301444243932576,
                    label_height=3.616076749251911,
                    label_scale=2.027123023002322,
                    link="link",
                    label="label",
                    name="name",
                ),
            ],
        )
        """
        _response = self._raw_client.create_graph(groups=groups, nodes=nodes, request_options=request_options)
        return _response.data

    def push_zed_box_logs(
        self, *, entries: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        entries : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.default.push_zed_box_logs(
            entries=["entries", "entries"],
        )
        """
        _response = self._raw_client.push_zed_box_logs(entries=entries, request_options=request_options)
        return _response.data


class AsyncDefaultClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDefaultClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDefaultClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDefaultClient
        """
        return self._raw_client

    async def get_capture_sessions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaptureSessionRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaptureSessionRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capture_sessions(ids=ids, request_options=request_options)
        return _response.data

    async def create_capture_session(
        self,
        *,
        device_type: DeviceType,
        data: core.File,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaptureSessionRead:
        """
        Parameters
        ----------
        device_type : DeviceType

        data : core.File
            See core.File for more documentation

        id : typing.Optional[str]

        name : typing.Optional[str]

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeviceType

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_capture_session(
                device_type=DeviceType.AR_FOUNDATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_capture_session(
            device_type=device_type,
            data=data,
            id=id,
            name=name,
            recorded_at=recorded_at,
            request_options=request_options,
        )
        return _response.data

    async def update_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaptureSessionRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaptureSessionRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, CaptureSessionBatchUpdate, DeviceType

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_capture_sessions(
                request=[
                    CaptureSessionBatchUpdate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        recorded_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                        device_type=DeviceType.AR_FOUNDATION,
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_capture_sessions(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    async def create_capture_sessions(
        self,
        *,
        request: typing.Sequence[CaptureSessionCreate],
        overwrite: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CaptureSessionRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[CaptureSessionCreate]

        overwrite : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CaptureSessionRead]
            Document created, URL follows

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, CaptureSessionCreate, DeviceType

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_capture_sessions(
                request=[
                    CaptureSessionCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        recorded_at=datetime.datetime.fromisoformat(
                            "2024-01-15 09:30:00+00:00",
                        ),
                        device_type=DeviceType.AR_FOUNDATION,
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_capture_sessions(
            request=request, overwrite=overwrite, request_options=request_options
        )
        return _response.data

    async def get_capture_sessions_expanded(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaptureSessionsExpanded:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionsExpanded
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_sessions_expanded()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capture_sessions_expanded(request_options=request_options)
        return _response.data

    async def get_capture_session(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaptureSessionRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionRead
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capture_session(id, request_options=request_options)
        return _response.data

    async def delete_capture_session(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_capture_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_capture_session(id, request_options=request_options)
        return _response.data

    async def update_capture_session(
        self,
        id: str,
        *,
        recorded_at: typing.Optional[dt.datetime] = OMIT,
        device_type: typing.Optional[DeviceType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaptureSessionRead:
        """
        Parameters
        ----------
        id : str

        recorded_at : typing.Optional[dt.datetime]
            datetime with the constraint that the value must have timezone info

        device_type : typing.Optional[DeviceType]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionRead
            Request fulfilled, document follows

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, DeviceType

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_capture_session(
                id="id",
                recorded_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                device_type=DeviceType.AR_FOUNDATION,
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_capture_session(
            id, recorded_at=recorded_at, device_type=device_type, name=name, request_options=request_options
        )
        return _response.data

    async def get_capture_session_reconstructions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_session_reconstructions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capture_session_reconstructions(id, request_options=request_options)
        return _response.data

    async def download_capture_session_tar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Stream Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.download_capture_session_tar(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_capture_session_tar(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_capture_session_manifest_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Stream Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_session_manifest_file(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_capture_session_manifest_file(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_capture_session_frames_csv(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Stream Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_session_frames_csv(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_capture_session_frames_csv(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_capture_session_image(
        self, id: str, frame_timestamp: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        frame_timestamp : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Stream Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_session_image(
                id="id",
                frame_timestamp=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_capture_session_image(
            id, frame_timestamp, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_capture_session_rig_config(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CaptureSessionManifest:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaptureSessionManifest
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_capture_session_rig_config(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capture_session_rig_config(id, request_options=request_options)
        return _response.data

    async def request_lease(self, *, request_options: typing.Optional[RequestOptions] = None) -> LeaseResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaseResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.request_lease()


        asyncio.run(main())
        """
        _response = await self._raw_client.request_lease(request_options=request_options)
        return _response.data

    async def update_progress(
        self,
        id: str,
        *,
        status: ReconstructionStatus,
        progress_current: typing.Optional[int] = OMIT,
        progress_total: typing.Optional[int] = OMIT,
        progress_attempt: typing.Optional[int] = OMIT,
        error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        status : ReconstructionStatus

        progress_current : typing.Optional[int]

        progress_total : typing.Optional[int]

        progress_attempt : typing.Optional[int]

        error : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ReconstructionStatus

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_progress(
                id="id",
                status=ReconstructionStatus.QUEUED,
                progress_current=0,
                progress_total=6,
                progress_attempt=1,
                error="error",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_progress(
            id,
            status=status,
            progress_current=progress_current,
            progress_total=progress_total,
            progress_attempt=progress_attempt,
            error=error,
            request_options=request_options,
        )
        return _response.data

    async def succeed_lease(
        self,
        id: str,
        *,
        total_images: typing.Optional[int] = OMIT,
        registered_images: typing.Optional[int] = OMIT,
        registration_rate: typing.Optional[float] = OMIT,
        num3d_points: typing.Optional[int] = OMIT,
        average_keypoints_per_image: typing.Optional[float] = OMIT,
        reprojection_pixel_error50th_percentile: typing.Optional[float] = OMIT,
        reprojection_pixel_error90th_percentile: typing.Optional[float] = OMIT,
        track_length50th_percentile: typing.Optional[float] = OMIT,
        percent_tracks_with_length_greater_than_or_equal_to3: typing.Optional[float] = OMIT,
        all_verified_matches: typing.Optional[int] = OMIT,
        all_verified_match_rate: typing.Optional[float] = OMIT,
        all_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        all_verified_match_inliers_median: typing.Optional[float] = OMIT,
        stereo_verified_matches: typing.Optional[int] = OMIT,
        stereo_verified_match_rate: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        stereo_verified_match_inliers_median: typing.Optional[float] = OMIT,
        same_sensor_verified_matches: typing.Optional[int] = OMIT,
        same_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        same_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        cross_sensor_verified_matches: typing.Optional[int] = OMIT,
        cross_sensor_verified_match_rate: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_mean: typing.Optional[float] = OMIT,
        cross_sensor_verified_match_inliers_median: typing.Optional[float] = OMIT,
        map_image_count: typing.Optional[int] = OMIT,
        map_point_count: typing.Optional[int] = OMIT,
        map_avg_track_length: typing.Optional[float] = OMIT,
        map_bounding_volume_m3: typing.Optional[float] = OMIT,
        map_viewpoint_diversity: typing.Optional[float] = OMIT,
        truth_alignment_rms_residual_m: typing.Optional[float] = OMIT,
        truth_alignment_max_residual_m: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        total_images : typing.Optional[int]
            Total number of input images considered for this reconstruction run.

        registered_images : typing.Optional[int]
            Number of images successfully registered into the final model.

        registration_rate : typing.Optional[float]
            Registration rate in percent: 100 × (registered_images / total_images). Computed after selecting the best reconstruction (max registered images).

        num3d_points : typing.Optional[int]
            Count of 3D points in the selected 'best' reconstruction.

        average_keypoints_per_image : typing.Optional[float]
            Average number of detected keypoints per image (after ALIKED extraction), computed across all images.

        reprojection_pixel_error50th_percentile : typing.Optional[float]
            Median (50th percentile) reprojection error in pixels across all valid 2D observations in registered images, measured using image.project_point(point3D.xyz) vs. observed 2D keypoint.

        reprojection_pixel_error90th_percentile : typing.Optional[float]
            90th percentile reprojection error in pixels across all valid 2D observations, computed the same way as the median.

        track_length50th_percentile : typing.Optional[float]
            Median (50th percentile) track length across 3D points in the selected model. Track length = number of distinct images observing the point.

        percent_tracks_with_length_greater_than_or_equal_to3 : typing.Optional[float]
            Percentage of 3D points whose track length is ≥ 3 (a common robustness threshold). Computed as 100 × (#points with length≥3 / #points).

        all_verified_matches : typing.Optional[int]
            Total number of verified matches across all image pairs.

        all_verified_match_rate : typing.Optional[float]
            Percentage of verified matches across all image pairs.

        all_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for all verified matches.

        all_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for all verified matches.

        stereo_verified_matches : typing.Optional[int]
            Number of verified matches for stereo pairs (same frame, different sensors).

        stereo_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for stereo pairs.

        stereo_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for stereo pairs.

        stereo_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for stereo pairs.

        same_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for same-sensor pairs (across frames).

        same_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for same-sensor pairs.

        same_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for same-sensor pairs.

        cross_sensor_verified_matches : typing.Optional[int]
            Number of verified matches for cross-sensor pairs (across frames).

        cross_sensor_verified_match_rate : typing.Optional[float]
            Percentage of verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_mean : typing.Optional[float]
            Mean number of inliers for verified matches for cross-sensor pairs.

        cross_sensor_verified_match_inliers_median : typing.Optional[float]
            Median number of inliers for verified matches for cross-sensor pairs.

        map_image_count : typing.Optional[int]
            Number of registered images in the reconstruction.

        map_point_count : typing.Optional[int]
            Number of triangulated 3D points in the reconstruction.

        map_avg_track_length : typing.Optional[float]
            Mean number of image observations per 3D point. Coarse density-of-evidence proxy.

        map_bounding_volume_m3 : typing.Optional[float]
            Convex-hull volume of registered camera centers, in cubic meters. Captures spatial extent; complements image_count which only captures coverage density.

        map_viewpoint_diversity : typing.Optional[float]
            1 - |mean(unit viewing direction)| across registered cameras. Zero when all cameras face the same way; approaches one as viewing directions spread uniformly. Discriminates panoramic sweeps from single-viewpoint maps even when the rest of the metrics agree.

        truth_alignment_rms_residual_m : typing.Optional[float]
            RMS over registered cameras of ||T·c_map - c_truth|| in meters, where T is the rigid Umeyama alignment from map to truth applied during reconstruction. Diagnostic for VIO-truth quality: small (~cm) means the truth poses are internally consistent with the COLMAP geometry; large values indicate VIO drift, scale errors, or other capture-time pose noise that disqualifies the capture from calibration.

        truth_alignment_max_residual_m : typing.Optional[float]
            Maximum over registered cameras of ||T·c_map - c_truth|| in meters. Companion to the RMS field; surfaces single-frame outliers that the RMS would smooth over.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.succeed_lease(
                id="id",
                total_images=0,
                registered_images=6,
                registration_rate=1.4658129805029452,
                num3d_points=5,
                average_keypoints_per_image=5.637376656633329,
                reprojection_pixel_error50th_percentile=2.3021358869347655,
                reprojection_pixel_error90th_percentile=7.061401241503109,
                track_length50th_percentile=9.301444243932576,
                percent_tracks_with_length_greater_than_or_equal_to3=3.616076749251911,
                all_verified_matches=2,
                all_verified_match_rate=4.145608029883936,
                all_verified_match_inliers_mean=7.386281948385884,
                all_verified_match_inliers_median=1.2315135367772556,
                stereo_verified_matches=1,
                stereo_verified_match_rate=1.4894159098541704,
                stereo_verified_match_inliers_mean=6.84685269835264,
                stereo_verified_match_inliers_median=7.457744773683766,
                same_sensor_verified_matches=1,
                same_sensor_verified_match_rate=4.965218492984954,
                same_sensor_verified_match_inliers_mean=5.025004791520295,
                same_sensor_verified_match_inliers_median=9.965781217890562,
                cross_sensor_verified_matches=9,
                cross_sensor_verified_match_rate=6.683562403749608,
                cross_sensor_verified_match_inliers_mean=8.762042012749001,
                cross_sensor_verified_match_inliers_median=9.018348186070783,
                map_image_count=6,
                map_point_count=3,
                map_avg_track_length=6.965117697638846,
                map_bounding_volume_m3=1.284659006116532,
                map_viewpoint_diversity=2.8841621266687802,
                truth_alignment_rms_residual_m=6.778324963048013,
                truth_alignment_max_residual_m=6.878052220127876,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.succeed_lease(
            id,
            total_images=total_images,
            registered_images=registered_images,
            registration_rate=registration_rate,
            num3d_points=num3d_points,
            average_keypoints_per_image=average_keypoints_per_image,
            reprojection_pixel_error50th_percentile=reprojection_pixel_error50th_percentile,
            reprojection_pixel_error90th_percentile=reprojection_pixel_error90th_percentile,
            track_length50th_percentile=track_length50th_percentile,
            percent_tracks_with_length_greater_than_or_equal_to3=percent_tracks_with_length_greater_than_or_equal_to3,
            all_verified_matches=all_verified_matches,
            all_verified_match_rate=all_verified_match_rate,
            all_verified_match_inliers_mean=all_verified_match_inliers_mean,
            all_verified_match_inliers_median=all_verified_match_inliers_median,
            stereo_verified_matches=stereo_verified_matches,
            stereo_verified_match_rate=stereo_verified_match_rate,
            stereo_verified_match_inliers_mean=stereo_verified_match_inliers_mean,
            stereo_verified_match_inliers_median=stereo_verified_match_inliers_median,
            same_sensor_verified_matches=same_sensor_verified_matches,
            same_sensor_verified_match_rate=same_sensor_verified_match_rate,
            same_sensor_verified_match_inliers_mean=same_sensor_verified_match_inliers_mean,
            same_sensor_verified_match_inliers_median=same_sensor_verified_match_inliers_median,
            cross_sensor_verified_matches=cross_sensor_verified_matches,
            cross_sensor_verified_match_rate=cross_sensor_verified_match_rate,
            cross_sensor_verified_match_inliers_mean=cross_sensor_verified_match_inliers_mean,
            cross_sensor_verified_match_inliers_median=cross_sensor_verified_match_inliers_median,
            map_image_count=map_image_count,
            map_point_count=map_point_count,
            map_avg_track_length=map_avg_track_length,
            map_bounding_volume_m3=map_bounding_volume_m3,
            map_viewpoint_diversity=map_viewpoint_diversity,
            truth_alignment_rms_residual_m=truth_alignment_rms_residual_m,
            truth_alignment_max_residual_m=truth_alignment_max_residual_m,
            request_options=request_options,
        )
        return _response.data

    async def fail_lease(
        self, id: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.fail_lease(
                id="id",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fail_lease(id, request=request, request_options=request_options)
        return _response.data

    async def get_reconstructions(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_ids: typing.Optional[typing.Sequence[str]] = None,
        capture_session_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ReconstructionRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        capture_session_ids : typing.Optional[typing.Sequence[str]]
            Optional list of capture session Ids to filter by

        capture_session_name : typing.Optional[str]
            Optional capture session name to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReconstructionRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_reconstructions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_reconstructions(
            ids=ids,
            capture_session_ids=capture_session_ids,
            capture_session_name=capture_session_name,
            request_options=request_options,
        )
        return _response.data

    async def create_reconstruction(
        self,
        *,
        create: ReconstructionCreate,
        options: typing.Optional[ReconstructionOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReconstructionRead:
        """
        Parameters
        ----------
        create : ReconstructionCreate

        options : typing.Optional[ReconstructionOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReconstructionRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ReconstructionCreate, ReconstructionOptions

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_reconstruction(
                create=ReconstructionCreate(
                    capture_session_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                ),
                options=ReconstructionOptions(
                    random_seed=0,
                    single_threaded=True,
                    neighbors_count=6,
                    rotation_threshold=1.4658129805029452,
                    lightglue_batch_size=5,
                    ransac_max_error=5.637376656633329,
                    ransac_min_inlier_ratio=2.3021358869347655,
                    use_prior_position=True,
                    rig_verification=True,
                    triangulation_minimum_angle=7.061401241503109,
                    triangulation_complete_max_reprojection_error=9.301444243932576,
                    triangulation_merge_max_reprojection_error=3.616076749251911,
                    mapper_filter_max_reprojection_error=2.027123023002322,
                    bundle_adjustment_refine_sensor_from_rig=True,
                    bundle_adjustment_refine_focal_length=True,
                    bundle_adjustment_refine_principal_point=True,
                    bundle_adjustment_refine_additional_params=True,
                    compression_opq_number_of_subvectors=4,
                    compression_opq_number_of_bits_per_subvector=7,
                    compression_opq_number_of_training_iterations=1,
                    pose_prior_position_sigma_m=1.0246457001441578,
                    max_keypoints_per_image=1,
                    held_out_frame_timestamps=[6, 6],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_reconstruction(
            create=create, options=options, request_options=request_options
        )
        return _response.data

    async def get_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReconstructionRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReconstructionRead
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_reconstruction(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_reconstruction(id, request_options=request_options)
        return _response.data

    async def delete_reconstruction(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_reconstruction(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_reconstruction(id, request_options=request_options)
        return _response.data

    async def get_reconstruction_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_reconstruction_localization_map(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_reconstruction_localization_map(id, request_options=request_options)
        return _response.data

    async def retry_reconstruction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReconstructionRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReconstructionRead
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.retry_reconstruction(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_reconstruction(id, request_options=request_options)
        return _response.data

    async def get_reconstruction_points(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AxisConvention

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_reconstruction_points(
                id="id",
                axis_convention=AxisConvention.OPENCV,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_reconstruction_points(
            id, axis_convention=axis_convention, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_reconstruction_frame_poses(
        self, id: str, *, axis_convention: AxisConvention, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        axis_convention : AxisConvention
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AxisConvention

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_reconstruction_frame_poses(
                id="id",
                axis_convention=AxisConvention.OPENCV,
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_reconstruction_frame_poses(
            id, axis_convention=axis_convention, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        reconstruction_ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LocalizationMapRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        reconstruction_ids : typing.Optional[typing.Sequence[str]]
            Optional list of Reconstruction Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalizationMapRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_localization_maps()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_localization_maps(
            ids=ids,
            reconstruction_ids=reconstruction_ids,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            radius=radius,
            request_options=request_options,
        )
        return _response.data

    async def create_localization_map(
        self,
        *,
        reconstruction_id: str,
        rotation_y: float,
        position_x: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_z: float,
        rotation_w: float,
        color: int,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalizationMapRead:
        """
        Parameters
        ----------
        reconstruction_id : str

        rotation_y : float

        position_x : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_z : float

        rotation_w : float

        color : int

        id : typing.Optional[str]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationMapRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_localization_map(
                reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                rotation_y=0.8008281904610115,
                position_x=6.027456183070403,
                position_y=1.4658129805029452,
                position_z=5.962133916683182,
                rotation_x=5.637376656633329,
                rotation_z=2.3021358869347655,
                rotation_w=7.061401241503109,
                color=9,
                active=True,
                lighting=3,
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_localization_map(
            reconstruction_id=reconstruction_id,
            rotation_y=rotation_y,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            rotation_x=rotation_x,
            rotation_z=rotation_z,
            rotation_w=rotation_w,
            color=color,
            id=id,
            active=active,
            lighting=lighting,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def delete_localization_maps(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_localization_maps(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_localization_maps(ids=ids, request_options=request_options)
        return _response.data

    async def update_localization_maps(
        self,
        *,
        request: typing.Sequence[LocalizationMapBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LocalizationMapRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[LocalizationMapBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalizationMapRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LocalizationMapBatchUpdate

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_localization_maps(
                request=[
                    LocalizationMapBatchUpdate(
                        reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        rotation_y=0.8008281904610115,
                        position_x=6.027456183070403,
                        position_y=1.4658129805029452,
                        position_z=5.962133916683182,
                        rotation_x=5.637376656633329,
                        rotation_z=2.3021358869347655,
                        rotation_w=7.061401241503109,
                        color=9,
                        active=True,
                        lighting=3,
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_localization_maps(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    async def get_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LocalizationMapRead:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationMapRead
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_localization_map(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_localization_map(id, request_options=request_options)
        return _response.data

    async def delete_localization_map(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_localization_map(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_localization_map(id, request_options=request_options)
        return _response.data

    async def update_localization_map(
        self,
        id: str,
        *,
        reconstruction_id: typing.Optional[str] = OMIT,
        rotation_y: typing.Optional[float] = OMIT,
        position_x: typing.Optional[float] = OMIT,
        position_y: typing.Optional[float] = OMIT,
        position_z: typing.Optional[float] = OMIT,
        rotation_x: typing.Optional[float] = OMIT,
        rotation_z: typing.Optional[float] = OMIT,
        rotation_w: typing.Optional[float] = OMIT,
        color: typing.Optional[int] = OMIT,
        active: typing.Optional[bool] = OMIT,
        lighting: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalizationMapRead:
        """
        Parameters
        ----------
        id : str

        reconstruction_id : typing.Optional[str]

        rotation_y : typing.Optional[float]

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        rotation_x : typing.Optional[float]

        rotation_z : typing.Optional[float]

        rotation_w : typing.Optional[float]

        color : typing.Optional[int]

        active : typing.Optional[bool]

        lighting : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationMapRead
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_localization_map(
                id="id",
                reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                rotation_y=0.8008281904610115,
                position_x=6.027456183070403,
                position_y=1.4658129805029452,
                position_z=5.962133916683182,
                rotation_x=5.637376656633329,
                rotation_z=2.3021358869347655,
                rotation_w=7.061401241503109,
                color=9,
                active=True,
                lighting=3,
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_localization_map(
            id,
            reconstruction_id=reconstruction_id,
            rotation_y=rotation_y,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            rotation_x=rotation_x,
            rotation_z=rotation_z,
            rotation_w=rotation_w,
            color=color,
            active=active,
            lighting=lighting,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def list_localization_evaluations(
        self,
        reconstruction_id: str,
        *,
        pipeline_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LocalizationEvaluationRead]:
        """
        Parameters
        ----------
        reconstruction_id : str

        pipeline_version : typing.Optional[str]
            Optional pipeline_version to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LocalizationEvaluationRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.list_localization_evaluations(
                reconstruction_id="reconstruction_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_localization_evaluations(
            reconstruction_id, pipeline_version=pipeline_version, request_options=request_options
        )
        return _response.data

    async def upsert_localization_evaluation(
        self,
        reconstruction_id_path_param: str,
        *,
        reconstruction_id: str,
        ransac_threshold: float,
        frame_timestamp: int,
        inlier_coverage: float,
        query_image_diagonal_px: float,
        reproj_error_median: float,
        inlier_ratio: float,
        retrieval_top_k: int,
        num_inliers: int,
        num_matches: int,
        num_correspondences: int,
        succeeded: bool,
        pipeline_version: str,
        id: typing.Optional[str] = OMIT,
        err_r_deg: typing.Optional[float] = OMIT,
        err_t_m: typing.Optional[float] = OMIT,
        pnp_covariance: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        se3residual: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LocalizationEvaluationRead:
        """
        Parameters
        ----------
        reconstruction_id_path_param : str

        reconstruction_id : str

        ransac_threshold : float

        frame_timestamp : int

        inlier_coverage : float

        query_image_diagonal_px : float

        reproj_error_median : float

        inlier_ratio : float

        retrieval_top_k : int

        num_inliers : int

        num_matches : int

        num_correspondences : int

        succeeded : bool

        pipeline_version : str

        id : typing.Optional[str]

        err_r_deg : typing.Optional[float]

        err_t_m : typing.Optional[float]

        pnp_covariance : typing.Optional[typing.Sequence[typing.Any]]

        se3residual : typing.Optional[typing.Sequence[typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LocalizationEvaluationRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.upsert_localization_evaluation(
                reconstruction_id_path_param="reconstruction_id",
                reconstruction_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                ransac_threshold=0.8008281904610115,
                frame_timestamp=6,
                inlier_coverage=1.4658129805029452,
                query_image_diagonal_px=5.962133916683182,
                reproj_error_median=5.637376656633329,
                inlier_ratio=2.3021358869347655,
                retrieval_top_k=7,
                num_inliers=9,
                num_matches=3,
                num_correspondences=2,
                succeeded=True,
                pipeline_version="pipeline_version",
                err_r_deg=4.145608029883936,
                err_t_m=7.386281948385884,
                pnp_covariance=["", ""],
                se3residual=["", ""],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_localization_evaluation(
            reconstruction_id_path_param,
            reconstruction_id=reconstruction_id,
            ransac_threshold=ransac_threshold,
            frame_timestamp=frame_timestamp,
            inlier_coverage=inlier_coverage,
            query_image_diagonal_px=query_image_diagonal_px,
            reproj_error_median=reproj_error_median,
            inlier_ratio=inlier_ratio,
            retrieval_top_k=retrieval_top_k,
            num_inliers=num_inliers,
            num_matches=num_matches,
            num_correspondences=num_correspondences,
            succeeded=succeeded,
            pipeline_version=pipeline_version,
            id=id,
            err_r_deg=err_r_deg,
            err_t_m=err_t_m,
            pnp_covariance=pnp_covariance,
            se3residual=se3residual,
            request_options=request_options,
        )
        return _response.data

    async def localize_image(
        self,
        *,
        map_ids: typing.List[str],
        camera_config: PinholeCameraConfig,
        axis_convention: AxisConvention,
        image: core.File,
        retrieval_top_k: typing.Optional[int] = OMIT,
        ransac_threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MapLocalization]:
        """
        Parameters
        ----------
        map_ids : typing.List[str]

        camera_config : PinholeCameraConfig

        axis_convention : AxisConvention

        image : core.File
            See core.File for more documentation

        retrieval_top_k : typing.Optional[int]

        ransac_threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapLocalization]
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AxisConvention,
            PinholeCameraConfig,
            PinholeCameraConfigOrientation,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.localize_image(
                map_ids=["map_ids"],
                camera_config=PinholeCameraConfig(
                    width=9,
                    height=3,
                    orientation=PinholeCameraConfigOrientation.TOP_LEFT,
                    fx=2.027123023002322,
                    fy=4.145608029883936,
                    cx=7.386281948385884,
                    cy=1.2315135367772556,
                ),
                axis_convention=AxisConvention.OPENCV,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.localize_image(
            map_ids=map_ids,
            camera_config=camera_config,
            axis_convention=axis_convention,
            image=image,
            retrieval_top_k=retrieval_top_k,
            ransac_threshold=ransac_threshold,
            request_options=request_options,
        )
        return _response.data

    async def get_localizer_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_localizer_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_localizer_version(request_options=request_options)
        return _response.data

    async def get_groups(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GroupRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_groups()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_groups(ids=ids, request_options=request_options)
        return _response.data

    async def create_group(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GroupRead:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        parent_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GroupRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_group(
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                name="name",
                parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_group(
            name=name, id=id, parent_id=parent_id, request_options=request_options
        )
        return _response.data

    async def delete_groups(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        cascade: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        cascade : typing.Optional[bool]
            If true, recursively delete children.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_groups(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_groups(ids=ids, cascade=cascade, request_options=request_options)
        return _response.data

    async def update_groups(
        self,
        *,
        request: typing.Sequence[GroupBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GroupRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GroupBatchUpdate

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_groups(
                request=[
                    GroupBatchUpdate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        name="name",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_groups(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    async def create_groups_batch(
        self, *, request: typing.Sequence[GroupCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GroupRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[GroupCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GroupRead]
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GroupCreate

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_groups_batch(
                request=[
                    GroupCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        name="name",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_groups_batch(request=request, request_options=request_options)
        return _response.data

    async def get_layers(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LayerRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LayerRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_layers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_layers(ids=ids, request_options=request_options)
        return _response.data

    async def create_layer(
        self, *, name: str, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> LayerRead:
        """
        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LayerRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_layer(
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_layer(name=name, id=id, request_options=request_options)
        return _response.data

    async def delete_layers(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_layers(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_layers(ids=ids, request_options=request_options)
        return _response.data

    async def update_layers(
        self,
        *,
        request: typing.Sequence[LayerBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LayerRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[LayerBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LayerRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LayerBatchUpdate

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_layers(
                request=[
                    LayerBatchUpdate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_layers(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    async def get_nodes(
        self,
        *,
        ids: typing.Optional[typing.Sequence[str]] = None,
        position_x: typing.Optional[float] = None,
        position_y: typing.Optional[float] = None,
        position_z: typing.Optional[float] = None,
        radius: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[NodeRead]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Sequence[str]]
            Optional list of Ids to filter by

        position_x : typing.Optional[float]

        position_y : typing.Optional[float]

        position_z : typing.Optional[float]

        radius : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NodeRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.get_nodes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nodes(
            ids=ids,
            position_x=position_x,
            position_y=position_y,
            position_z=position_z,
            radius=radius,
            request_options=request_options,
        )
        return _response.data

    async def create_node(
        self,
        *,
        rotation_z: float,
        position_y: float,
        position_z: float,
        rotation_x: float,
        rotation_y: float,
        rotation_w: float,
        position_x: float,
        link_type: LinkType,
        label_type: LabelType,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        layer_id: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        label_width: typing.Optional[float] = OMIT,
        label_height: typing.Optional[float] = OMIT,
        label_scale: typing.Optional[float] = OMIT,
        link: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NodeRead:
        """
        Parameters
        ----------
        rotation_z : float

        position_y : float

        position_z : float

        rotation_x : float

        rotation_y : float

        rotation_w : float

        position_x : float

        link_type : LinkType

        label_type : LabelType

        id : typing.Optional[str]

        active : typing.Optional[bool]

        layer_id : typing.Optional[str]

        parent_id : typing.Optional[str]

        label_width : typing.Optional[float]

        label_height : typing.Optional[float]

        label_scale : typing.Optional[float]

        link : typing.Optional[str]

        label : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NodeRead
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LabelType, LinkType

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_node(
                id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                rotation_z=0.8008281904610115,
                position_y=6.027456183070403,
                position_z=1.4658129805029452,
                rotation_x=5.962133916683182,
                rotation_y=5.637376656633329,
                rotation_w=2.3021358869347655,
                position_x=7.061401241503109,
                link_type=LinkType.NONE,
                label_type=LabelType.AUTOMATIC,
                active=True,
                layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                label_width=9.301444243932576,
                label_height=3.616076749251911,
                label_scale=2.027123023002322,
                link="link",
                label="label",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_node(
            rotation_z=rotation_z,
            position_y=position_y,
            position_z=position_z,
            rotation_x=rotation_x,
            rotation_y=rotation_y,
            rotation_w=rotation_w,
            position_x=position_x,
            link_type=link_type,
            label_type=label_type,
            id=id,
            active=active,
            layer_id=layer_id,
            parent_id=parent_id,
            label_width=label_width,
            label_height=label_height,
            label_scale=label_scale,
            link=link,
            label=label,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def delete_nodes(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of Ids to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.delete_nodes(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_nodes(ids=ids, request_options=request_options)
        return _response.data

    async def update_nodes(
        self,
        *,
        request: typing.Sequence[NodeBatchUpdate],
        allow_missing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[NodeRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeBatchUpdate]

        allow_missing : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NodeRead]
            Request fulfilled, document follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LabelType, LinkType, NodeBatchUpdate

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.update_nodes(
                request=[
                    NodeBatchUpdate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        rotation_z=0.8008281904610115,
                        position_y=6.027456183070403,
                        position_z=1.4658129805029452,
                        rotation_x=5.962133916683182,
                        rotation_y=5.637376656633329,
                        rotation_w=2.3021358869347655,
                        position_x=7.061401241503109,
                        link_type=LinkType.NONE,
                        label_type=LabelType.AUTOMATIC,
                        active=True,
                        layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        label_width=9.301444243932576,
                        label_height=3.616076749251911,
                        label_scale=2.027123023002322,
                        link="link",
                        label="label",
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_nodes(
            request=request, allow_missing=allow_missing, request_options=request_options
        )
        return _response.data

    async def create_nodes_batch(
        self, *, request: typing.Sequence[NodeCreate], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[NodeRead]:
        """
        Parameters
        ----------
        request : typing.Sequence[NodeCreate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NodeRead]
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LabelType, LinkType, NodeCreate

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_nodes_batch(
                request=[
                    NodeCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        rotation_z=0.8008281904610115,
                        position_y=6.027456183070403,
                        position_z=1.4658129805029452,
                        rotation_x=5.962133916683182,
                        rotation_y=5.637376656633329,
                        rotation_w=2.3021358869347655,
                        position_x=7.061401241503109,
                        link_type=LinkType.NONE,
                        label_type=LabelType.AUTOMATIC,
                        active=True,
                        layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        label_width=9.301444243932576,
                        label_height=3.616076749251911,
                        label_scale=2.027123023002322,
                        link="link",
                        label="label",
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nodes_batch(request=request, request_options=request_options)
        return _response.data

    async def create_graph(
        self,
        *,
        groups: typing.Optional[typing.Sequence[GroupBatchCreate]] = OMIT,
        nodes: typing.Optional[typing.Sequence[NodeBatchCreate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateGraphResponse:
        """
        Parameters
        ----------
        groups : typing.Optional[typing.Sequence[GroupBatchCreate]]

        nodes : typing.Optional[typing.Sequence[NodeBatchCreate]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateGraphResponse
            Document created, URL follows

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            GroupBatchCreate,
            LabelType,
            LinkType,
            NodeBatchCreate,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.create_graph(
                groups=[
                    GroupBatchCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        name="name",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    ),
                    GroupBatchCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        name="name",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                    ),
                ],
                nodes=[
                    NodeBatchCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        rotation_z=0.8008281904610115,
                        position_y=6.027456183070403,
                        position_z=1.4658129805029452,
                        rotation_x=5.962133916683182,
                        rotation_y=5.637376656633329,
                        rotation_w=2.3021358869347655,
                        position_x=7.061401241503109,
                        link_type=LinkType.NONE,
                        label_type=LabelType.AUTOMATIC,
                        active=True,
                        layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        label_width=9.301444243932576,
                        label_height=3.616076749251911,
                        label_scale=2.027123023002322,
                        link="link",
                        label="label",
                        name="name",
                    ),
                    NodeBatchCreate(
                        id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        rotation_z=0.8008281904610115,
                        position_y=6.027456183070403,
                        position_z=1.4658129805029452,
                        rotation_x=5.962133916683182,
                        rotation_y=5.637376656633329,
                        rotation_w=2.3021358869347655,
                        position_x=7.061401241503109,
                        link_type=LinkType.NONE,
                        label_type=LabelType.AUTOMATIC,
                        active=True,
                        layer_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                        label_width=9.301444243932576,
                        label_height=3.616076749251911,
                        label_scale=2.027123023002322,
                        link="link",
                        label="label",
                        name="name",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_graph(groups=groups, nodes=nodes, request_options=request_options)
        return _response.data

    async def push_zed_box_logs(
        self, *, entries: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        entries : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.default.push_zed_box_logs(
                entries=["entries", "entries"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.push_zed_box_logs(entries=entries, request_options=request_options)
        return _response.data
