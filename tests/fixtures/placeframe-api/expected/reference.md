# Reference
## Default
<details><summary><code>client.default.<a href="src/fern/default/client.py#L60-L88">get_capture_sessions</a>(...) -> typing.List[CaptureSessionRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_sessions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` — Optional list of Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L90-L140">create_capture_session</a>(...) -> CaptureSessionRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeviceType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.create_capture_session(
    data="example_data",
    device_type=DeviceType.AR_FOUNDATION,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_type:** `DeviceType` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**recorded_at:** `typing.Optional[datetime.datetime]` — datetime with the constraint that the value must have timezone info
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L142-L187">update_capture_sessions</a>(...) -> typing.List[CaptureSessionRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CaptureSessionBatchUpdate, DeviceType
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.update_capture_sessions(
    request=[
        CaptureSessionBatchUpdate(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            recorded_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            device_type=DeviceType.AR_FOUNDATION,
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[CaptureSessionBatchUpdate]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L189-L234">create_capture_sessions</a>(...) -> typing.List[CaptureSessionRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CaptureSessionCreate, DeviceType
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.create_capture_sessions(
    request=[
        CaptureSessionCreate(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            recorded_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            device_type=DeviceType.AR_FOUNDATION,
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[CaptureSessionCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**overwrite:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L236-L258">get_capture_sessions_expanded</a>() -> CaptureSessionsExpanded</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_sessions_expanded()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L260-L286">get_capture_session</a>(...) -> CaptureSessionRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_session(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L288-L311">delete_capture_session</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_capture_session(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L313-L361">update_capture_session</a>(...) -> CaptureSessionRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeviceType
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.update_capture_session(
    id="id",
    recorded_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    device_type=DeviceType.AR_FOUNDATION,
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**recorded_at:** `typing.Optional[datetime.datetime]` — datetime with the constraint that the value must have timezone info
    
</dd>
</dl>

<dl>
<dd>

**device_type:** `typing.Optional[DeviceType]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L363-L389">get_capture_session_reconstructions</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_session_reconstructions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L391-L417">download_capture_session_tar</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.download_capture_session_tar(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L419-L445">get_capture_session_manifest_file</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_session_manifest_file(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L447-L473">get_capture_session_frames_csv</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_session_frames_csv(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L475-L504">get_capture_session_image</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_session_image(
    id="id",
    frame_timestamp=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**frame_timestamp:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L506-L532">get_capture_session_rig_config</a>(...) -> CaptureSessionManifest</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_capture_session_rig_config(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L534-L554">request_lease</a>() -> LeaseResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.request_lease()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L556-L612">update_progress</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ReconstructionStatus
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.update_progress(
    id="id",
    status=ReconstructionStatus.QUEUED,
    progress_current=0,
    progress_total=6,
    progress_attempt=1,
    error="error",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `ReconstructionStatus` 
    
</dd>
</dl>

<dl>
<dd>

**progress_current:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**progress_total:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**progress_attempt:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**error:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L614-L837">succeed_lease</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**total_images:** `typing.Optional[int]` — Total number of input images considered for this reconstruction run.
    
</dd>
</dl>

<dl>
<dd>

**registered_images:** `typing.Optional[int]` — Number of images successfully registered into the final model.
    
</dd>
</dl>

<dl>
<dd>

**registration_rate:** `typing.Optional[float]` — Registration rate in percent: 100 × (registered_images / total_images). Computed after selecting the best reconstruction (max registered images).
    
</dd>
</dl>

<dl>
<dd>

**num3d_points:** `typing.Optional[int]` — Count of 3D points in the selected 'best' reconstruction.
    
</dd>
</dl>

<dl>
<dd>

**average_keypoints_per_image:** `typing.Optional[float]` — Average number of detected keypoints per image (after ALIKED extraction), computed across all images.
    
</dd>
</dl>

<dl>
<dd>

**reprojection_pixel_error50th_percentile:** `typing.Optional[float]` — Median (50th percentile) reprojection error in pixels across all valid 2D observations in registered images, measured using image.project_point(point3D.xyz) vs. observed 2D keypoint.
    
</dd>
</dl>

<dl>
<dd>

**reprojection_pixel_error90th_percentile:** `typing.Optional[float]` — 90th percentile reprojection error in pixels across all valid 2D observations, computed the same way as the median.
    
</dd>
</dl>

<dl>
<dd>

**track_length50th_percentile:** `typing.Optional[float]` — Median (50th percentile) track length across 3D points in the selected model. Track length = number of distinct images observing the point.
    
</dd>
</dl>

<dl>
<dd>

**percent_tracks_with_length_greater_than_or_equal_to3:** `typing.Optional[float]` — Percentage of 3D points whose track length is ≥ 3 (a common robustness threshold). Computed as 100 × (#points with length≥3 / #points).
    
</dd>
</dl>

<dl>
<dd>

**all_verified_matches:** `typing.Optional[int]` — Total number of verified matches across all image pairs.
    
</dd>
</dl>

<dl>
<dd>

**all_verified_match_rate:** `typing.Optional[float]` — Percentage of verified matches across all image pairs.
    
</dd>
</dl>

<dl>
<dd>

**all_verified_match_inliers_mean:** `typing.Optional[float]` — Mean number of inliers for all verified matches.
    
</dd>
</dl>

<dl>
<dd>

**all_verified_match_inliers_median:** `typing.Optional[float]` — Median number of inliers for all verified matches.
    
</dd>
</dl>

<dl>
<dd>

**stereo_verified_matches:** `typing.Optional[int]` — Number of verified matches for stereo pairs (same frame, different sensors).
    
</dd>
</dl>

<dl>
<dd>

**stereo_verified_match_rate:** `typing.Optional[float]` — Percentage of verified matches for stereo pairs.
    
</dd>
</dl>

<dl>
<dd>

**stereo_verified_match_inliers_mean:** `typing.Optional[float]` — Mean number of inliers for verified matches for stereo pairs.
    
</dd>
</dl>

<dl>
<dd>

**stereo_verified_match_inliers_median:** `typing.Optional[float]` — Median number of inliers for verified matches for stereo pairs.
    
</dd>
</dl>

<dl>
<dd>

**same_sensor_verified_matches:** `typing.Optional[int]` — Number of verified matches for same-sensor pairs (across frames).
    
</dd>
</dl>

<dl>
<dd>

**same_sensor_verified_match_rate:** `typing.Optional[float]` — Percentage of verified matches for same-sensor pairs.
    
</dd>
</dl>

<dl>
<dd>

**same_sensor_verified_match_inliers_mean:** `typing.Optional[float]` — Mean number of inliers for verified matches for same-sensor pairs.
    
</dd>
</dl>

<dl>
<dd>

**same_sensor_verified_match_inliers_median:** `typing.Optional[float]` — Median number of inliers for verified matches for same-sensor pairs.
    
</dd>
</dl>

<dl>
<dd>

**cross_sensor_verified_matches:** `typing.Optional[int]` — Number of verified matches for cross-sensor pairs (across frames).
    
</dd>
</dl>

<dl>
<dd>

**cross_sensor_verified_match_rate:** `typing.Optional[float]` — Percentage of verified matches for cross-sensor pairs.
    
</dd>
</dl>

<dl>
<dd>

**cross_sensor_verified_match_inliers_mean:** `typing.Optional[float]` — Mean number of inliers for verified matches for cross-sensor pairs.
    
</dd>
</dl>

<dl>
<dd>

**cross_sensor_verified_match_inliers_median:** `typing.Optional[float]` — Median number of inliers for verified matches for cross-sensor pairs.
    
</dd>
</dl>

<dl>
<dd>

**map_image_count:** `typing.Optional[int]` — Number of registered images in the reconstruction.
    
</dd>
</dl>

<dl>
<dd>

**map_point_count:** `typing.Optional[int]` — Number of triangulated 3D points in the reconstruction.
    
</dd>
</dl>

<dl>
<dd>

**map_avg_track_length:** `typing.Optional[float]` — Mean number of image observations per 3D point. Coarse density-of-evidence proxy.
    
</dd>
</dl>

<dl>
<dd>

**map_bounding_volume_m3:** `typing.Optional[float]` — Convex-hull volume of registered camera centers, in cubic meters. Captures spatial extent; complements image_count which only captures coverage density.
    
</dd>
</dl>

<dl>
<dd>

**map_viewpoint_diversity:** `typing.Optional[float]` — 1 - |mean(unit viewing direction)| across registered cameras. Zero when all cameras face the same way; approaches one as viewing directions spread uniformly. Discriminates panoramic sweeps from single-viewpoint maps even when the rest of the metrics agree.
    
</dd>
</dl>

<dl>
<dd>

**truth_alignment_rms_residual_m:** `typing.Optional[float]` — RMS over registered cameras of ||T·c_map - c_truth|| in meters, where T is the rigid Umeyama alignment from map to truth applied during reconstruction. Diagnostic for VIO-truth quality: small (~cm) means the truth poses are internally consistent with the COLMAP geometry; large values indicate VIO drift, scale errors, or other capture-time pose noise that disqualifies the capture from calibration.
    
</dd>
</dl>

<dl>
<dd>

**truth_alignment_max_residual_m:** `typing.Optional[float]` — Maximum over registered cameras of ||T·c_map - c_truth|| in meters. Companion to the RMS field; surfaces single-frame outliers that the RMS would smooth over.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L839-L865">fail_lease</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.fail_lease(
    id="id",
    request="string",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L867-L908">get_reconstructions</a>(...) -> typing.List[ReconstructionRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_reconstructions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` — Optional list of Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**capture_session_ids:** `typing.Optional[typing.List[str]]` — Optional list of capture session Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**capture_session_name:** `typing.Optional[str]` — Optional capture session name to filter by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L910-L972">create_reconstruction</a>(...) -> ReconstructionRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ReconstructionCreate, ReconstructionOptions
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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
        held_out_frame_timestamps=[
            6,
            6
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**create:** `ReconstructionCreate` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[ReconstructionOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L974-L1000">get_reconstruction</a>(...) -> ReconstructionRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_reconstruction(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1002-L1025">delete_reconstruction</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_reconstruction(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1027-L1053">get_reconstruction_localization_map</a>(...) -> str</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_reconstruction_localization_map(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1055-L1081">retry_reconstruction</a>(...) -> ReconstructionRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.retry_reconstruction(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1083-L1115">get_reconstruction_points</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AxisConvention
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_reconstruction_points(
    id="id",
    axis_convention=AxisConvention.OPENCV,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**axis_convention:** `AxisConvention` — List of Ids to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1117-L1149">get_reconstruction_frame_poses</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AxisConvention
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_reconstruction_frame_poses(
    id="id",
    axis_convention=AxisConvention.OPENCV,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**axis_convention:** `AxisConvention` — List of Ids to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1151-L1203">get_localization_maps</a>(...) -> typing.List[LocalizationMapRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_localization_maps()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` — Optional list of Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**reconstruction_ids:** `typing.Optional[typing.List[str]]` — Optional list of Reconstruction Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**position_x:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_y:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_z:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**radius:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1205-L1297">create_localization_map</a>(...) -> LocalizationMapRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**reconstruction_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_y:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**position_x:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**position_y:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**position_z:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_x:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_z:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_w:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**color:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lighting:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1299-L1328">delete_localization_maps</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_localization_maps(
    ids=[
        "ids"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of Ids to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1330-L1380">update_localization_maps</a>(...) -> typing.List[LocalizationMapRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, LocalizationMapBatchUpdate
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[LocalizationMapBatchUpdate]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1382-L1408">get_localization_map</a>(...) -> LocalizationMapRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_localization_map(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1410-L1433">delete_localization_map</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_localization_map(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1435-L1527">update_localization_map</a>(...) -> LocalizationMapRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**reconstruction_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_y:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_x:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_y:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_z:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_x:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_z:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**rotation_w:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**color:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lighting:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1529-L1564">list_localization_evaluations</a>(...) -> typing.List[LocalizationEvaluationRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.list_localization_evaluations(
    reconstruction_id="reconstruction_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**reconstruction_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pipeline_version:** `typing.Optional[str]` — Optional pipeline_version to filter by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1566-L1688">upsert_localization_evaluation</a>(...) -> LocalizationEvaluationRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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
    pnp_covariance=[
        "",
        ""
    ],
    se3residual=[
        "",
        ""
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**reconstruction_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**reconstruction_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ransac_threshold:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**frame_timestamp:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**inlier_coverage:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**query_image_diagonal_px:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**reproj_error_median:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**inlier_ratio:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**retrieval_top_k:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**num_inliers:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**num_matches:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**num_correspondences:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**succeeded:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**pipeline_version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**err_r_deg:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**err_t_m:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**pnp_covariance:** `typing.Optional[typing.List[typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**se3residual:** `typing.Optional[typing.List[typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1690-L1758">localize_image</a>(...) -> typing.List[MapLocalization]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PinholeCameraConfig, PinholeCameraConfigOrientation, AxisConvention
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.localize_image(
    image="example_image",
    map_ids=[
        "map_ids"
    ],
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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**map_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**camera_config:** `PinholeCameraConfig` 
    
</dd>
</dl>

<dl>
<dd>

**axis_convention:** `AxisConvention` 
    
</dd>
</dl>

<dl>
<dd>

**image:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**retrieval_top_k:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**ransac_threshold:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1760-L1780">get_localizer_version</a>() -> str</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_localizer_version()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1782-L1810">get_groups</a>(...) -> typing.List[GroupRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_groups()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` — Optional list of Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1812-L1851">create_group</a>(...) -> GroupRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.create_group(
    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    name="name",
    parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `GroupCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1853-L1886">delete_groups</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_groups(
    ids=[
        "ids"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of Ids to delete
    
</dd>
</dl>

<dl>
<dd>

**cascade:** `typing.Optional[bool]` — If true, recursively delete children.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1888-L1928">update_groups</a>(...) -> typing.List[GroupRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GroupBatchUpdate
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.update_groups(
    request=[
        GroupBatchUpdate(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
            parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[GroupBatchUpdate]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1930-L1962">create_groups_batch</a>(...) -> typing.List[GroupRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GroupCreate
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.create_groups_batch(
    request=[
        GroupCreate(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
            parent_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[GroupCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1964-L1992">get_layers</a>(...) -> typing.List[LayerRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_layers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` — Optional list of Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L1994-L2023">create_layer</a>(...) -> LayerRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.create_layer(
    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2025-L2054">delete_layers</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_layers(
    ids=[
        "ids"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of Ids to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2056-L2095">update_layers</a>(...) -> typing.List[LayerRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, LayerBatchUpdate
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.update_layers(
    request=[
        LayerBatchUpdate(
            id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[LayerBatchUpdate]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2097-L2144">get_nodes</a>(...) -> typing.List[NodeRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.get_nodes()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` — Optional list of Ids to filter by
    
</dd>
</dl>

<dl>
<dd>

**position_x:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_y:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**position_z:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**radius:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2146-L2268">create_node</a>(...) -> NodeRead</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, LinkType, LabelType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `NodeCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2270-L2299">delete_nodes</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.delete_nodes(
    ids=[
        "ids"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — List of Ids to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2301-L2357">update_nodes</a>(...) -> typing.List[NodeRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NodeBatchUpdate, LinkType, LabelType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[NodeBatchUpdate]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2359-L2407">create_nodes_batch</a>(...) -> typing.List[NodeRead]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NodeCreate, LinkType, LabelType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[NodeCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2409-L2496">create_graph</a>(...) -> CreateGraphResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GroupBatchCreate, NodeBatchCreate, LinkType, LabelType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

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
        )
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
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**groups:** `typing.Optional[typing.List[GroupBatchCreate]]` 
    
</dd>
</dl>

<dl>
<dd>

**nodes:** `typing.Optional[typing.List[NodeBatchCreate]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.default.<a href="src/fern/default/client.py#L2498-L2523">push_zed_box_logs</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.default.push_zed_box_logs(
    entries=[
        "entries",
        "entries"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entries:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

