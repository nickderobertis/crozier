# Reference
## Activities
<details><summary><code>client.activities.<a href="src/fern/activities/client.py#L32-L88">get_activities</a>(...) -> typing.List[ActivityResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of activities for the selected asset or album. The activities are returned in sorted order, with the oldest activities appearing first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.activities.get_activities(
    album_id="albumId",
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

**album_id:** `str` — Album ID
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `typing.Optional[str]` — Asset ID (if activity is for an asset)
    
</dd>
</dl>

<dl>
<dd>

**level:** `typing.Optional[ReactionLevel]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ReactionType]` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — Filter by user ID
    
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

<details><summary><code>client.activities.<a href="src/fern/activities/client.py#L90-L139">create_activity</a>(...) -> ActivityResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a like or a comment for an album, or an asset in an album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ReactionType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.activities.create_activity(
    album_id="albumId",
    type=ReactionType.COMMENT,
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

**album_id:** `str` — Album ID
    
</dd>
</dl>

<dl>
<dd>

**type:** `ReactionType` 
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `typing.Optional[str]` — Asset ID (if activity is for an asset)
    
</dd>
</dl>

<dl>
<dd>

**comment:** `typing.Optional[str]` — Comment text (required if type is comment)
    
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

<details><summary><code>client.activities.<a href="src/fern/activities/client.py#L141-L182">get_activity_statistics</a>(...) -> ActivityStatisticsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the number of likes and comments for a given album or asset in an album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.activities.get_activity_statistics(
    album_id="albumId",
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

**album_id:** `str` — Album ID
    
</dd>
</dl>

<dl>
<dd>

**asset_id:** `typing.Optional[str]` — Asset ID (if activity is for an asset)
    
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

<details><summary><code>client.activities.<a href="src/fern/activities/client.py#L184-L212">delete_activity</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a like or comment from a given album or asset in an album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.activities.delete_activity(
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

## Authentication (admin)
<details><summary><code>client.authentication_admin.<a href="src/fern/authentication_admin/client.py#L25-L49">unlink_all_o_auth_accounts_admin</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unlinks all OAuth accounts associated with user accounts in the system.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication_admin.unlink_all_o_auth_accounts_admin()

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

## Config (admin)
<details><summary><code>client.config_admin.<a href="src/fern/config_admin/client.py#L51-L76">get_admin_config</a>() -> AdminConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve admin configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_admin.get_admin_config()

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

<details><summary><code>client.config_admin.<a href="src/fern/config_admin/client.py#L78-L505">update_admin_config</a>(...) -> AdminConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the system configuration with a new system configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AdminConfigBackupsDto, AdminConfigDatabaseBackupDto, AdminConfigFFmpegDto, TranscodeHwAccel, AudioCodec, VideoContainer, VideoCodec, CqMode, AdminConfigFFmpegRealtimeDto, ToneMapping, TranscodePolicy, AdminConfigImageDto, Colorspace, AdminConfigGeneratedFullsizeImageDto, ImageFormat, AdminConfigGeneratedImageDto, AdminConfigIntegrityChecksDto, AdminConfigIntegrityChecksumJobDto, AdminConfigIntegrityJobDto, AdminConfigJobDto, AdminConfigJobSettingsDto, AdminConfigLibraryDto, AdminConfigLibraryScanDto, AdminConfigLibraryWatchDto, AdminConfigLoggingDto, LogLevel, AdminConfigMachineLearningDto, AdminConfigMachineLearningAvailabilityChecksDto, AdminConfigClipDto, AdminConfigDuplicateDetectionDto, AdminConfigFacialRecognitionDto, AdminConfigOcrDto, AdminConfigMapDto, AdminConfigMetadataDto, AdminConfigFacesDto, AdminConfigNewVersionCheckDto, ReleaseChannel, AdminConfigNightlyTasksDto, AdminConfigNotificationsDto, AdminConfigSmtpDto, AdminConfigSmtpTransportDto, AdminConfigOAuthDto, OAuthTokenEndpointAuthMethod, AdminConfigPasswordLoginDto, AdminConfigReverseGeocodingDto, AdminConfigServerDto, AdminConfigStorageTemplateDto, AdminConfigTemplatesDto, AdminConfigTemplateEmailsDto, AdminConfigThemeDto, AdminConfigTrashDto, AdminConfigUserDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_admin.update_admin_config(
    backup=AdminConfigBackupsDto(
        database=AdminConfigDatabaseBackupDto(
            cron_expression="cronExpression",
            enabled=True,
            keep_last_amount=1,
        ),
    ),
    ffmpeg=AdminConfigFFmpegDto(
        accel=TranscodeHwAccel.NVENC,
        accel_decode=True,
        accepted_audio_codecs=[
            AudioCodec.MP3
        ],
        accepted_containers=[
            VideoContainer.MOV
        ],
        accepted_video_codecs=[
            VideoCodec.H264
        ],
        bframes=1,
        cq_mode=CqMode.AUTO,
        crf=1,
        gop_size=1,
        max_bitrate="maxBitrate",
        preferred_hw_device="preferredHwDevice",
        preset="preset",
        realtime=AdminConfigFFmpegRealtimeDto(
            enabled=True,
            resolutions=[
                1
            ],
            video_codecs=[
                VideoCodec.H264
            ],
        ),
        refs=1,
        target_audio_codec=AudioCodec.MP3,
        target_resolution="targetResolution",
        target_video_codec=VideoCodec.H264,
        temporal_aq=True,
        threads=1,
        tonemap=ToneMapping.HABLE,
        transcode=TranscodePolicy.ALL,
        two_pass=True,
    ),
    image=AdminConfigImageDto(
        colorspace=Colorspace.SRGB,
        extract_embedded=True,
        fullsize=AdminConfigGeneratedFullsizeImageDto(
            enabled=True,
            format=ImageFormat.JPEG,
            quality=1,
        ),
        preview=AdminConfigGeneratedImageDto(
            format=ImageFormat.JPEG,
            quality=1,
            size=1,
        ),
        thumbnail=AdminConfigGeneratedImageDto(
            format=ImageFormat.JPEG,
            quality=1,
            size=1,
        ),
    ),
    integrity_checks=AdminConfigIntegrityChecksDto(
        checksum_files=AdminConfigIntegrityChecksumJobDto(
            cron_expression="cronExpression",
            enabled=True,
            percentage_limit=1.1,
            time_limit=1,
        ),
        missing_files=AdminConfigIntegrityJobDto(
            cron_expression="cronExpression",
            enabled=True,
        ),
        untracked_files=AdminConfigIntegrityJobDto(
            cron_expression="cronExpression",
            enabled=True,
        ),
    ),
    job=AdminConfigJobDto(
        background_task=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        editor=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        face_detection=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        integrity_check=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        library=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        metadata_extraction=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        migration=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        notifications=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        ocr=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        search=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        sidecar=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        smart_search=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        thumbnail_generation=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        video_conversion=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        workflow=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
    ),
    library=AdminConfigLibraryDto(
        scan=AdminConfigLibraryScanDto(
            cron_expression="cronExpression",
            enabled=True,
        ),
        watch=AdminConfigLibraryWatchDto(
            enabled=True,
        ),
    ),
    logging=AdminConfigLoggingDto(
        enabled=True,
        level=LogLevel.VERBOSE,
    ),
    machine_learning=AdminConfigMachineLearningDto(
        availability_checks=AdminConfigMachineLearningAvailabilityChecksDto(
            enabled=True,
            interval=1,
            timeout=1,
        ),
        clip=AdminConfigClipDto(
            enabled=True,
            model_name="modelName",
        ),
        duplicate_detection=AdminConfigDuplicateDetectionDto(
            enabled=True,
            max_distance=1.1,
        ),
        enabled=True,
        facial_recognition=AdminConfigFacialRecognitionDto(
            enabled=True,
            max_distance=1.1,
            min_faces=1,
            min_score=1.1,
            model_name="modelName",
        ),
        ocr=AdminConfigOcrDto(
            enabled=True,
            max_resolution=1,
            min_detection_score=1.1,
            min_recognition_score=1.1,
            model_name="modelName",
        ),
        urls=[
            "urls"
        ],
    ),
    map_=AdminConfigMapDto(
        dark_style="darkStyle",
        enabled=True,
        light_style="lightStyle",
    ),
    metadata=AdminConfigMetadataDto(
        faces=AdminConfigFacesDto(
            import_=True,
        ),
    ),
    new_version_check=AdminConfigNewVersionCheckDto(
        channel=ReleaseChannel.STABLE,
        enabled=True,
    ),
    nightly_tasks=AdminConfigNightlyTasksDto(
        cluster_new_faces=True,
        database_cleanup=True,
        generate_memories=True,
        missing_thumbnails=True,
        start_time="startTime",
        sync_quota_usage=True,
    ),
    notifications=AdminConfigNotificationsDto(
        smtp=AdminConfigSmtpDto(
            enabled=True,
            from_="from",
            reply_to="replyTo",
            transport=AdminConfigSmtpTransportDto(
                host="host",
                ignore_cert=True,
                password="password",
                port=1,
                secure=True,
                username="username",
            ),
        ),
    ),
    oauth=AdminConfigOAuthDto(
        allow_insecure_requests=True,
        auto_launch=True,
        auto_register=True,
        button_text="buttonText",
        client_id="clientId",
        client_secret="clientSecret",
        default_storage_quota=None,
        enabled=True,
        end_session_endpoint="endSessionEndpoint",
        issuer_url="issuerUrl",
        mobile_override_enabled=True,
        mobile_redirect_uri="mobileRedirectUri",
        profile_signing_algorithm="profileSigningAlgorithm",
        prompt="prompt",
        role_claim="roleClaim",
        scope="scope",
        signing_algorithm="signingAlgorithm",
        storage_label_claim="storageLabelClaim",
        storage_quota_claim="storageQuotaClaim",
        timeout=1,
        token_endpoint_auth_method=OAuthTokenEndpointAuthMethod.CLIENT_SECRET_POST,
    ),
    password_login=AdminConfigPasswordLoginDto(
        enabled=True,
    ),
    reverse_geocoding=AdminConfigReverseGeocodingDto(
        enabled=True,
    ),
    server=AdminConfigServerDto(
        external_domain="externalDomain",
        login_page_message="loginPageMessage",
        public_users=True,
    ),
    storage_template=AdminConfigStorageTemplateDto(
        enabled=True,
        hash_verification_enabled=True,
        template="template",
    ),
    templates=AdminConfigTemplatesDto(
        email=AdminConfigTemplateEmailsDto(
            album_invite_template="albumInviteTemplate",
            album_update_template="albumUpdateTemplate",
            welcome_template="welcomeTemplate",
        ),
    ),
    theme=AdminConfigThemeDto(
        custom_css="customCss",
    ),
    trash=AdminConfigTrashDto(
        days=1,
        enabled=True,
    ),
    user=AdminConfigUserDto(
        delete_delay=1,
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

**request:** `AdminConfigDto` 
    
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

<details><summary><code>client.config_admin.<a href="src/fern/config_admin/client.py#L507-L532">get_admin_config_defaults</a>() -> AdminConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the default value of every system configuration property.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_admin.get_admin_config_defaults()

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

## Database Backups (admin)
<details><summary><code>client.database_backups_admin.<a href="src/fern/database_backups_admin/client.py#L30-L57">list_database_backups</a>() -> DatabaseBackupListResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of the successful and failed backups
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.database_backups_admin.list_database_backups()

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

<details><summary><code>client.database_backups_admin.<a href="src/fern/database_backups_admin/client.py#L59-L90">delete_database_backup</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a backup by its filename
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.database_backups_admin.delete_database_backup(
    backups=[
        "backups"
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

**backups:** `typing.List[str]` — Backup filenames to delete
    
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

<details><summary><code>client.database_backups_admin.<a href="src/fern/database_backups_admin/client.py#L92-L116">start_database_restore_flow</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Put Immich into maintenance mode to restore a backup (Immich must not be configured)
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.database_backups_admin.start_database_restore_flow()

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

<details><summary><code>client.database_backups_admin.<a href="src/fern/database_backups_admin/client.py#L118-L147">upload_database_backup</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads .sql/.sql.gz file to restore backup from
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.database_backups_admin.upload_database_backup(
    file="example_file",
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

**file:** `typing.Optional[core.File]` — Database backup file
    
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

<details><summary><code>client.database_backups_admin.<a href="src/fern/database_backups_admin/client.py#L149-L168">download_database_backup</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Downloads the database backup file
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.database_backups_admin.download_database_backup(...)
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

**filename:** `str` 
    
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

## Maintenance (admin)
<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L35-L79">get_integrity_report</a>(...) -> IntegrityReportResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all flagged items by integrity report type
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, IntegrityReport
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.get_integrity_report(
    type=IntegrityReport.UNTRACKED_FILE,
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

**type:** `IntegrityReport` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of items per page
    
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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L81-L109">delete_integrity_report</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a given report item and perform corresponding deletion (e.g. trash asset, delete file)
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.delete_integrity_report(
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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L111-L130">get_integrity_report_file</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download the untracked/broken file if one exists
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.maintenance_admin.get_integrity_report_file(...)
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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L132-L151">get_integrity_report_csv</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all integrity report entries for a given type as a CSV
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.maintenance_admin.get_integrity_report_csv(...)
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

**type:** `IntegrityReport` 
    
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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L153-L180">get_integrity_report_summary</a>() -> IntegrityReportSummaryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a count of the items flagged in each integrity report
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.get_integrity_report_summary()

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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L182-L221">set_maintenance_mode</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Put Immich into or take it out of maintenance mode
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MaintenanceAction
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.set_maintenance_mode(
    action=MaintenanceAction.START,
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

**action:** `MaintenanceAction` 
    
</dd>
</dl>

<dl>
<dd>

**restore_backup_filename:** `typing.Optional[str]` — Restore backup filename
    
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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L223-L250">detect_prior_install</a>() -> MaintenanceDetectInstallResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Collect integrity checks and other heuristics about local data.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.detect_prior_install()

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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L252-L282">maintenance_login</a>(...) -> MaintenanceAuthDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Login with maintenance token or cookie to receive current information and perform further actions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.maintenance_login()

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

**token:** `typing.Optional[str]` — Maintenance token
    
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

<details><summary><code>client.maintenance_admin.<a href="src/fern/maintenance_admin/client.py#L284-L311">get_maintenance_status</a>() -> MaintenanceStatusResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch information about the currently running maintenance action.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance_admin.get_maintenance_status()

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

## Notifications (admin)
<details><summary><code>client.notifications_admin.<a href="src/fern/notifications_admin/client.py#L35-L102">create_notification</a>(...) -> NotificationDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new notification for a specific user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications_admin.create_notification(
    title="title",
    user_id="userId",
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

**title:** `str` — Notification title
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — User ID to send notification to
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[typing.Dict[str, typing.Any]]` — Additional notification data
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Notification description
    
</dd>
</dl>

<dl>
<dd>

**level:** `typing.Optional[NotificationLevel]` 
    
</dd>
</dl>

<dl>
<dd>

**read_at:** `typing.Optional[datetime.datetime]` — Date when notification was read
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[NotificationType]` 
    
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

<details><summary><code>client.notifications_admin.<a href="src/fern/notifications_admin/client.py#L104-L141">get_notification_template_admin</a>(...) -> TemplateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a preview of the provided email template.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications_admin.get_notification_template_admin(
    name="name",
    template="template",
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

**template:** `str` — Template name
    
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

<details><summary><code>client.notifications_admin.<a href="src/fern/notifications_admin/client.py#L143-L201">send_test_email_admin</a>(...) -> TestEmailResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a test email using the provided SMTP configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AdminConfigSmtpTransportDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications_admin.send_test_email_admin(
    enabled=True,
    from_="from",
    reply_to="replyTo",
    transport=AdminConfigSmtpTransportDto(
        host="host",
        ignore_cert=True,
        password="password",
        port=1,
        secure=True,
        username="username",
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

**request:** `AdminConfigSmtpDto` 
    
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

## Users (admin)
<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L50-L89">search_users_admin</a>(...) -> typing.List[UserAdminResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search for users.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.search_users_admin()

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

**id:** `typing.Optional[str]` — User ID filter
    
</dd>
</dl>

<dl>
<dd>

**with_deleted:** `typing.Optional[bool]` — Include deleted users
    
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L91-L175">create_user_admin</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.create_user_admin(
    email="email",
    name="name",
    password="password",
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

**email:** `str` — User email
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — User name
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — User password
    
</dd>
</dl>

<dl>
<dd>

**avatar_color:** `typing.Optional[UserAvatarColor]` 
    
</dd>
</dl>

<dl>
<dd>

**is_admin:** `typing.Optional[bool]` — Grant admin privileges
    
</dd>
</dl>

<dl>
<dd>

**notify:** `typing.Optional[bool]` — Send notification email
    
</dd>
</dl>

<dl>
<dd>

**pin_code:** `typing.Optional[str]` — PIN code
    
</dd>
</dl>

<dl>
<dd>

**quota_size_in_bytes:** `typing.Optional[int]` — Storage quota in bytes
    
</dd>
</dl>

<dl>
<dd>

**should_change_password:** `typing.Optional[bool]` — Require password change on next login
    
</dd>
</dl>

<dl>
<dd>

**storage_label:** `typing.Optional[str]` — Storage label
    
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L177-L208">get_user_admin</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve  a specific user by their ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.get_user_admin(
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L210-L291">update_user_admin</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.update_user_admin(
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

**avatar_color:** `typing.Optional[UserAvatarColor]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — User email
    
</dd>
</dl>

<dl>
<dd>

**is_admin:** `typing.Optional[bool]` — Grant admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — User name
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — User password
    
</dd>
</dl>

<dl>
<dd>

**pin_code:** `typing.Optional[str]` — PIN code
    
</dd>
</dl>

<dl>
<dd>

**quota_size_in_bytes:** `typing.Optional[int]` — Storage quota in bytes
    
</dd>
</dl>

<dl>
<dd>

**should_change_password:** `typing.Optional[bool]` — Require password change on next login
    
</dd>
</dl>

<dl>
<dd>

**storage_label:** `typing.Optional[str]` — Storage label
    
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L293-L327">delete_user_admin</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.delete_user_admin(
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

**force:** `typing.Optional[bool]` — Force delete even if user has assets
    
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L329-L384">get_user_calendar_heatmap_admin</a>(...) -> CalendarHeatmapResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve activity counts for a specified period, in a calendar heatmap format.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.get_user_calendar_heatmap_admin(
    id="id",
    from_=datetime.date.fromisoformat("2024-01-01"),
    to=datetime.date.fromisoformat("2024-01-01"),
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

**from:** `typing.Optional[datetime.date]` — Start date in UTC
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — End date in UTC
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[CalendarHeatmapType]` 
    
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L386-L417">get_user_preferences_admin</a>(...) -> UserPreferencesResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the preferences of a specific user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.get_user_preferences_admin(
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L419-L508">update_user_preferences_admin</a>(...) -> UserPreferencesResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the preferences of a specific user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.update_user_preferences_admin(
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

**request:** `UserPreferencesUpdateDto` 
    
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L510-L541">restore_user_admin</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restore a previously deleted user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.restore_user_admin(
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L543-L574">get_user_sessions_admin</a>(...) -> typing.List[SessionResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all sessions for a specific user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.get_user_sessions_admin(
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

<details><summary><code>client.users_admin.<a href="src/fern/users_admin/client.py#L576-L623">get_user_statistics_admin</a>(...) -> AssetStatsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve asset statistics for a specific user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users_admin.get_user_statistics_admin(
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

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_trashed:** `typing.Optional[bool]` — Filter by trash status
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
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

## Albums
<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L37-L88">get_all_albums</a>(...) -> typing.List[AlbumResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of albums available to the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.get_all_albums()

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

**asset_id:** `typing.Optional[str]` — Filter albums containing this asset ID (ignores other parameters)
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Album ID
    
</dd>
</dl>

<dl>
<dd>

**is_owned:** `typing.Optional[bool]` — Filter by ownership: true = only owned, false = only shared-with-me, undefined = no filter
    
</dd>
</dl>

<dl>
<dd>

**is_shared:** `typing.Optional[bool]` — Filter by shared status: true = only shared, false = not shared, undefined = no filter
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Album name (exact match)
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L90-L143">create_album</a>(...) -> AlbumResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new album. The album can also be created with initial users and assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.create_album(
    album_name="albumName",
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

**album_name:** `str` — Album name
    
</dd>
</dl>

<dl>
<dd>

**album_users:** `typing.Optional[typing.List[AlbumUserCreateDto]]` — Album users
    
</dd>
</dl>

<dl>
<dd>

**asset_ids:** `typing.Optional[typing.List[str]]` — Initial asset IDs
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Album description
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L145-L187">add_assets_to_albums</a>(...) -> AlbumsAddAssetsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a list of asset IDs and album IDs to add each asset to each album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.add_assets_to_albums(
    album_ids=[
        "albumIds"
    ],
    asset_ids=[
        "assetIds"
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

**album_ids:** `typing.List[str]` — Album IDs
    
</dd>
</dl>

<dl>
<dd>

**asset_ids:** `typing.List[str]` — Asset IDs
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L189-L216">get_album_statistics</a>() -> AlbumStatisticsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns statistics about the albums available to the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.get_album_statistics()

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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L218-L258">get_album_info</a>(...) -> AlbumResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about a specific album by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.get_album_info(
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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L260-L288">delete_album</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific album by its ID. Note the album is initially trashed and then immediately scheduled for deletion, but relies on a background job to complete the process.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.delete_album(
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L290-L351">update_album_info</a>(...) -> AlbumResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the information of a specific album by its ID. This endpoint can be used to update the album name, description, sort order, etc. However, it is not used to add or remove assets or users from the album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.update_album_info(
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

**album_name:** `typing.Optional[str]` — Album name
    
</dd>
</dl>

<dl>
<dd>

**album_thumbnail_asset_id:** `typing.Optional[str]` — Album thumbnail asset ID
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Album description
    
</dd>
</dl>

<dl>
<dd>

**is_activity_enabled:** `typing.Optional[bool]` — Enable activity feed
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[AssetOrder]` 
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L353-L388">add_assets_to_album</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple assets to a specific album by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.add_assets_to_album(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L390-L425">remove_asset_from_album</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove multiple assets from a specific album by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.remove_asset_from_album(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L427-L467">get_album_map_markers</a>(...) -> typing.List[MapMarkerResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve map marker information for a specific album by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.get_album_map_markers(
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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L469-L507">update_album_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the role for a specific user in a specific album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AlbumUserRole
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.update_album_user(
    id="id",
    user_id="userId",
    role=AlbumUserRole.EDITOR,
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

**id:** `str` — Album ID
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — Album user ID, or "me" to reference the current user.
    
</dd>
</dl>

<dl>
<dd>

**role:** `AlbumUserRole` 
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L509-L544">remove_user_from_album</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a user from an album. Use an ID of "me" to leave a shared album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.remove_user_from_album(
    id="id",
    user_id="userId",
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

**id:** `str` — Album ID
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — Album user ID, or "me" to reference the current user.
    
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

<details><summary><code>client.albums.<a href="src/fern/albums/client.py#L546-L589">add_users_to_album</a>(...) -> AlbumResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Share an album with multiple users. Each user can be given a specific role in the album.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AlbumUserAddDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.albums.add_users_to_album(
    id="id",
    album_users=[
        AlbumUserAddDto(
            user_id="userId",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**album_users:** `typing.List[AlbumUserAddDto]` — Album users to add
    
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

## API keys
<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L31-L58">get_api_keys</a>() -> typing.List[ApiKeyResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all API keys of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_api_keys()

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

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L60-L99">create_api_key</a>(...) -> ApiKeyCreateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new API key. It will be limited to the permissions specified.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Permission
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.create_api_key(
    permissions=[
        Permission.ALL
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

**permissions:** `typing.List[Permission]` — List of permissions
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — API key name
    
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

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L101-L126">get_my_api_key</a>() -> ApiKeyResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the API key that is used to access this endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_my_api_key()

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

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L128-L157">get_api_key</a>(...) -> ApiKeyResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve an API key by its ID. The current user must own this API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_api_key(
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

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L159-L203">update_api_key</a>(...) -> ApiKeyResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the name and permissions of an API key by its ID. The current user must own this API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.update_api_key(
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

**name:** `typing.Optional[str]` — API key name
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `typing.Optional[typing.List[Permission]]` — List of permissions
    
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

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L205-L233">delete_api_key</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an API key identified by its ID. The current user must own this API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.delete_api_key(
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

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L235-L266">rotate_api_key</a>(...) -> ApiKeyCreateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a new secret for an API key, immediately invalidating the previous one. The current user must own this API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.rotate_api_key(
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

## Asset files
<details><summary><code>client.asset_files.<a href="src/fern/asset_files/client.py#L27-L85">search_asset_files</a>(...) -> typing.List[AssetFileResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all matching asset files.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.asset_files.search_asset_files(
    asset_id="assetId",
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

**asset_id:** `str` — Asset ID to filter files by
    
</dd>
</dl>

<dl>
<dd>

**is_edited:** `typing.Optional[bool]` — The file was generated from an edit
    
</dd>
</dl>

<dl>
<dd>

**is_progressive:** `typing.Optional[bool]` — The file is a progressively encoded JPEG
    
</dd>
</dl>

<dl>
<dd>

**is_transparent:** `typing.Optional[bool]` — The file is transparent
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AssetFileType]` — Filter by type of file
    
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

<details><summary><code>client.asset_files.<a href="src/fern/asset_files/client.py#L87-L118">get_asset_file</a>(...) -> AssetFileResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns metadata about a specific asset file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.asset_files.get_asset_file(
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

<details><summary><code>client.asset_files.<a href="src/fern/asset_files/client.py#L120-L148">delete_asset_file</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a file and remove it from the database.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.asset_files.delete_asset_file(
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

<details><summary><code>client.asset_files.<a href="src/fern/asset_files/client.py#L150-L169">download_asset_file</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Serve the contents of a specific asset file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.asset_files.download_asset_file(...)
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

## Assets
<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L46-L148">upload_asset</a>(...) -> AssetMediaResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads a new asset to the server.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.upload_asset(
    asset_data="example_assetData",
    sidecar_data="example_sidecarData",
    file_created_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    file_modified_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**asset_data:** `core.File` — Asset file data
    
</dd>
</dl>

<dl>
<dd>

**file_created_at:** `datetime.datetime` — File creation date
    
</dd>
</dl>

<dl>
<dd>

**file_modified_at:** `datetime.datetime` — File modification date
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**immich_checksum:** `typing.Optional[str]` — sha1 checksum that can be used for duplicate detection before the file is uploaded
    
</dd>
</dl>

<dl>
<dd>

**duration:** `typing.Optional[int]` — Duration in milliseconds (for videos)
    
</dd>
</dl>

<dl>
<dd>

**filename:** `typing.Optional[str]` — Filename
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Mark as favorite
    
</dd>
</dl>

<dl>
<dd>

**live_photo_video_id:** `typing.Optional[str]` — Live photo video ID
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.List[AssetMetadataUpsertItemDto]]` — Asset metadata items
    
</dd>
</dl>

<dl>
<dd>

**sidecar_data:** `typing.Optional[core.File]` — Sidecar file data
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L150-L236">update_assets</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates multiple assets at the same time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.update_assets(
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

**ids:** `typing.List[str]` — Asset IDs to update
    
</dd>
</dl>

<dl>
<dd>

**date_time_original:** `typing.Optional[str]` — Original date and time
    
</dd>
</dl>

<dl>
<dd>

**date_time_relative:** `typing.Optional[int]` — Relative time offset in minutes
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Asset description
    
</dd>
</dl>

<dl>
<dd>

**duplicate_id:** `typing.Optional[str]` — Duplicate ID
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Mark as favorite
    
</dd>
</dl>

<dl>
<dd>

**latitude:** `typing.Optional[float]` — Latitude coordinate
    
</dd>
</dl>

<dl>
<dd>

**longitude:** `typing.Optional[float]` — Longitude coordinate
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Rating in range [1-5] (starred), -1 (rejected), or null (unrated)
    
</dd>
</dl>

<dl>
<dd>

**time_zone:** `typing.Optional[str]` — Time zone (IANA timezone)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L238-L276">delete_assets</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes multiple assets at the same time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.delete_assets(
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

**ids:** `typing.List[str]` — IDs to process
    
</dd>
</dl>

<dl>
<dd>

**force:** `typing.Optional[bool]` — Force delete even if in use
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L278-L318">check_bulk_upload</a>(...) -> AssetBulkUploadCheckResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Determine which assets have already been uploaded to the server based on their SHA1 checksums.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetBulkUploadCheckItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.check_bulk_upload(
    assets=[
        AssetBulkUploadCheckItem(
            checksum="checksum",
            id="id",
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

**assets:** `typing.List[AssetBulkUploadCheckItem]` — Assets to check
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L320-L388">copy_asset</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Copy asset information like albums, tags, etc. from one asset to another.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.copy_asset(
    source_id="sourceId",
    target_id="targetId",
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

**source_id:** `str` — Source asset ID
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` — Target asset ID
    
</dd>
</dl>

<dl>
<dd>

**albums:** `typing.Optional[bool]` — Copy album associations
    
</dd>
</dl>

<dl>
<dd>

**favorite:** `typing.Optional[bool]` — Copy favorite status
    
</dd>
</dl>

<dl>
<dd>

**shared_links:** `typing.Optional[bool]` — Copy shared links
    
</dd>
</dl>

<dl>
<dd>

**sidecar:** `typing.Optional[bool]` — Copy sidecar file
    
</dd>
</dl>

<dl>
<dd>

**stack:** `typing.Optional[bool]` — Copy stack association
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L390-L428">run_asset_jobs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run a specific job on a set of assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetJobName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.run_asset_jobs(
    asset_ids=[
        "assetIds"
    ],
    name=AssetJobName.REFRESH_FACES,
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

**asset_ids:** `typing.List[str]` — Asset IDs
    
</dd>
</dl>

<dl>
<dd>

**name:** `AssetJobName` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L430-L471">update_bulk_asset_metadata</a>(...) -> typing.List[AssetMetadataBulkResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert metadata key-value pairs for multiple assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetMetadataBulkUpsertItemDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.update_bulk_asset_metadata(
    items=[
        AssetMetadataBulkUpsertItemDto(
            asset_id="assetId",
            key="key",
            value={
                "key": "value"
            },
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

**items:** `typing.List[AssetMetadataBulkUpsertItemDto]` — Metadata items to upsert
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L473-L512">delete_bulk_asset_metadata</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete metadata key-value pairs for multiple assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetMetadataBulkDeleteItemDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.delete_bulk_asset_metadata(
    items=[
        AssetMetadataBulkDeleteItemDto(
            asset_id="assetId",
            key="key",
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

**items:** `typing.List[AssetMetadataBulkDeleteItemDto]` — Metadata items to delete
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L514-L556">get_asset_statistics</a>(...) -> AssetStatsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve various statistics about the assets owned by the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_asset_statistics()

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

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_trashed:** `typing.Optional[bool]` — Filter by trash status
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L558-L598">get_asset_info</a>(...) -> AssetResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve detailed information about a specific asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_asset_info(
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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L600-L676">update_asset</a>(...) -> AssetResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update information of a specific asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.update_asset(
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

**date_time_original:** `typing.Optional[str]` — Original date and time
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Asset description
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Mark as favorite
    
</dd>
</dl>

<dl>
<dd>

**latitude:** `typing.Optional[float]` — Latitude coordinate
    
</dd>
</dl>

<dl>
<dd>

**live_photo_video_id:** `typing.Optional[str]` — Live photo video ID
    
</dd>
</dl>

<dl>
<dd>

**longitude:** `typing.Optional[float]` — Longitude coordinate
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Rating in range [1-5] (starred), -1 (rejected), or null (unrated)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L678-L709">get_asset_edits</a>(...) -> AssetEditsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a series of edit actions (crop, rotate, mirror) associated with the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_asset_edits(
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L711-L765">edit_asset</a>(...) -> AssetEditsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Apply a series of edit actions (crop, rotate, mirror) to the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetEditActionItemDto, AssetEditAction, CropParameters
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.edit_asset(
    id="id",
    edits=[
        AssetEditActionItemDto(
            action=AssetEditAction.CROP,
            parameters=CropParameters(
                height=1,
                width=1,
                x=1,
                y=1,
            ),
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**edits:** `typing.List[AssetEditActionItemDto]` — List of edit actions to apply (crop, rotate, or mirror)
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L767-L795">remove_asset_edits</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes all edit actions (crop, rotate, mirror) associated with the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.remove_asset_edits(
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L797-L828">get_asset_metadata</a>(...) -> typing.List[AssetMetadataResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all metadata key-value pairs associated with the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_asset_metadata(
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L830-L874">update_asset_metadata</a>(...) -> typing.List[AssetMetadataResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update or add metadata key-value pairs for the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetMetadataUpsertItemDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.update_asset_metadata(
    id="id",
    items=[
        AssetMetadataUpsertItemDto(
            key="key",
            value={
                "key": "value"
            },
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**items:** `typing.List[AssetMetadataUpsertItemDto]` — Metadata items to upsert
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L876-L912">get_asset_metadata_by_key</a>(...) -> AssetMetadataResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the value of a specific metadata key associated with the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_asset_metadata_by_key(
    id="id",
    key="key",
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

**id:** `str` — Asset ID
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Metadata key
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L914-L949">delete_asset_metadata</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific metadata key-value pair associated with the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.delete_asset_metadata(
    id="id",
    key="key",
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

**id:** `str` — Asset ID
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Metadata key
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L951-L982">get_asset_ocr</a>(...) -> typing.List[AssetOcrResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all OCR (Optical Character Recognition) data associated with the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_asset_ocr(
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L984-L1018">download_asset</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Downloads the original file of the specified asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.assets.download_asset(...)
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

**edited:** `typing.Optional[bool]` — Return edited asset if available
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L1020-L1057">view_asset</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the thumbnail image for the specified asset. Viewing the fullsize thumbnail might redirect to downloadAsset, which requires a different permission.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.assets.view_asset(...)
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

**edited:** `typing.Optional[bool]` — Return edited asset if available
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[AssetMediaSize]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L1059-L1087">play_asset_video</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams the video file for the specified asset. This endpoint also supports byte range requests.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.assets.play_asset_video(...)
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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L1089-L1128">get_main_playlist</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an HLS main playlist with all available variants for the asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_main_playlist(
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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L1130-L1173">end_session</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Releases server resources for the streaming session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.end_session(
    id="id",
    session_id="sessionId",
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

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L1175-L1233">get_media_playlist</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an HLS media playlist for one variant of the streaming session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_media_playlist(
    id="id",
    session_id="sessionId",
    variant_index=1,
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

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**variant_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**immich_hls_pos:** `typing.Optional[float]` 
    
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

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L1235-L1284">get_segment</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams an HLS init segment (init.mp4) or media segment (seg_N.m4s).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.assets.get_segment(...)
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

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**variant_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**filename:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**immich_hls_msn:** `typing.Optional[int]` 
    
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

## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L34-L76">sign_up_admin</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create the first admin user in the system.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.sign_up_admin(
    email="testuser@email.com",
    name="Admin",
    password="password",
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

**email:** `str` — User email
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — User name
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — User password
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L78-L127">change_password</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the password of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.change_password(
    new_password="password",
    password="password",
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

**new_password:** `str` — New password (min 8 characters)
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — Current password
    
</dd>
</dl>

<dl>
<dd>

**invalidate_sessions:** `typing.Optional[bool]` — Invalidate all other sessions
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L129-L165">login</a>(...) -> LoginResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Login with username and password and receive a session token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.login(
    email="testuser@email.com",
    password="password",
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

**email:** `str` — User email
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — User password
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L167-L192">logout</a>() -> LogoutResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Logout the current user and invalidate the session token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.logout()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L194-L223">setup_pin_code</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Setup a new pin code for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.setup_pin_code(
    pin_code="123456",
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

**pin_code:** `str` — PIN code (4-6 digits)
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L225-L269">change_pin_code</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the pin code for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.change_pin_code(
    new_pin_code="newPinCode",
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

**new_pin_code:** `str` — New PIN code (4-6 digits)
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — User password (required if PIN code is not provided)
    
</dd>
</dl>

<dl>
<dd>

**pin_code:** `typing.Optional[str]` — New PIN code (4-6 digits)
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L271-L309">reset_pin_code</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reset the pin code for the current user by providing the account password
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.reset_pin_code()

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

**password:** `typing.Optional[str]` — User password (required if PIN code is not provided)
    
</dd>
</dl>

<dl>
<dd>

**pin_code:** `typing.Optional[str]` — New PIN code (4-6 digits)
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L311-L335">lock_auth_session</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove elevated access to locked assets from the current session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.lock_auth_session()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L337-L375">unlock_auth_session</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Temporarily grant the session elevated access to locked assets by providing the correct PIN code.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.unlock_auth_session()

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

**password:** `typing.Optional[str]` — User password (required if PIN code is not provided)
    
</dd>
</dl>

<dl>
<dd>

**pin_code:** `typing.Optional[str]` — New PIN code (4-6 digits)
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L377-L402">get_auth_status</a>() -> AuthStatusResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get information about the current session, including whether the user has a password, and if the session can access locked assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.get_auth_status()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L404-L431">validate_access_token</a>() -> ValidateAccessTokenResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate the current authorization method is still valid.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.validate_access_token()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L433-L478">start_o_auth</a>(...) -> OAuthAuthorizeResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiate the OAuth authorization process.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.start_o_auth(
    redirect_uri="redirectUri",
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

**redirect_uri:** `str` — OAuth redirect URI
    
</dd>
</dl>

<dl>
<dd>

**code_challenge:** `typing.Optional[str]` — OAuth code challenge (PKCE)
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — OAuth state parameter
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L480-L509">logout_o_auth</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Logout the OAuth account and invalidate the session specified by the sid claim or all sessions if the sid claim is not present.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.logout_o_auth(
    logout_token="logout_token",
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

**request:** `OAuthBackchannelLogoutDto` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L511-L556">finish_o_auth</a>(...) -> LoginResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Complete the OAuth authorization process by exchanging the authorization code for a session token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.finish_o_auth(
    url="url",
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

**request:** `OAuthCallbackDto` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L558-L603">link_o_auth_account</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Link an OAuth account to the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.link_o_auth_account(
    url="url",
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

**request:** `OAuthCallbackDto` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L605-L629">redirect_o_auth_to_mobile</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests to this URL are automatically forwarded to the mobile app, and is used in some cases for OAuth redirecting.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.redirect_o_auth_to_mobile()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L631-L656">unlink_o_auth_account</a>() -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unlink the OAuth account from the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.unlink_o_auth_account()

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

## Cluster groups
<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L30-L57">get_cluster_group_requests</a>() -> typing.List[ClusterGroupRequestResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the pending requests for the current user to join a cluster group.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.get_cluster_group_requests()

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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L59-L87">delete_cluster_group_request</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a pending request to join a cluster group.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.delete_cluster_group_request(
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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L89-L117">accept_cluster_group_request</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Join the cluster group the request was created for.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.accept_cluster_group_request(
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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L119-L147">leave_cluster_group</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Move the current user into a new cluster group of their own.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.leave_cluster_group(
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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L149-L179">cluster_group_regenerate_people</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Forcefully re-run facial recognition for all faces of users in this group.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.cluster_group_regenerate_people(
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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L181-L212">get_cluster_group_requests_for_group</a>(...) -> typing.List[ClusterGroupRequestResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the pending requests for other users to join the cluster group.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.get_cluster_group_requests_for_group(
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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L214-L249">create_cluster_group_request</a>(...) -> ClusterGroupRequestResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ask another user to join the cluster group of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.create_cluster_group_request(
    id="id",
    user_id="userId",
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

**user_id:** `str` — User to invite into the cluster group
    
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

<details><summary><code>client.cluster_groups.<a href="src/fern/cluster_groups/client.py#L251-L282">get_cluster_group_users</a>(...) -> typing.List[UserResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the users that are a member of the cluster group.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cluster_groups.get_cluster_group_users(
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

## Config (user)
<details><summary><code>client.config_user.<a href="src/fern/config_user/client.py#L26-L51">get_user_config</a>() -> UserConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the system configuration properties that are visible to logged in users.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_user.get_user_config()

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

<details><summary><code>client.config_user.<a href="src/fern/config_user/client.py#L53-L78">get_user_config_defaults</a>() -> UserConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the default value of the configuration properties that are visible to logged in users.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_user.get_user_config_defaults()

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

## Download
<details><summary><code>client.download.<a href="src/fern/download/client.py#L29-L73">archive</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download a ZIP archive containing the specified assets. The assets must have been previously requested via the "getDownloadInfo" endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.download.archive(...)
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

**asset_ids:** `typing.List[str]` — Asset IDs
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**archive_name:** `typing.Optional[str]` — The name of the archive to download, without extension
    
</dd>
</dl>

<dl>
<dd>

**edited:** `typing.Optional[bool]` — Download edited asset if available
    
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

<details><summary><code>client.download.<a href="src/fern/download/client.py#L75-L134">get_download_info</a>(...) -> DownloadResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about how to request a download for the specified assets or album. The response includes groups of assets that can be downloaded together.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.download.get_download_info()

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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**album_id:** `typing.Optional[str]` — Album ID to download
    
</dd>
</dl>

<dl>
<dd>

**archive_size:** `typing.Optional[int]` — Archive size limit in bytes
    
</dd>
</dl>

<dl>
<dd>

**asset_ids:** `typing.Optional[typing.List[str]]` — Asset IDs to download
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — User ID to download assets from
    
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

## Duplicates
<details><summary><code>client.duplicates.<a href="src/fern/duplicates/client.py#L31-L58">get_asset_duplicates</a>() -> typing.List[DuplicateResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of duplicate assets available to the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.duplicates.get_asset_duplicates()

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

<details><summary><code>client.duplicates.<a href="src/fern/duplicates/client.py#L60-L91">delete_duplicates</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete multiple duplicate assets specified by their IDs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.duplicates.delete_duplicates(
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

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.duplicates.<a href="src/fern/duplicates/client.py#L93-L134">resolve_duplicates</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve duplicate groups by synchronizing metadata across assets and deleting/trashing duplicates.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DuplicateResolveGroupDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.duplicates.resolve_duplicates(
    groups=[
        DuplicateResolveGroupDto(
            duplicate_id="duplicateId",
            keep_asset_ids=[
                "keepAssetIds"
            ],
            trash_asset_ids=[
                "trashAssetIds"
            ],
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

**groups:** `typing.List[DuplicateResolveGroupDto]` — List of duplicate groups to resolve
    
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

<details><summary><code>client.duplicates.<a href="src/fern/duplicates/client.py#L136-L164">delete_duplicate</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Dismiss a duplicate group by its ID, unlinking all assets in the group without deleting them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.duplicates.delete_duplicate(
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

## Faces
<details><summary><code>client.faces.<a href="src/fern/faces/client.py#L30-L62">get_faces</a>(...) -> typing.List[AssetFaceResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all faces belonging to an asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.faces.get_faces(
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

**id:** `str` — Face ID
    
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

<details><summary><code>client.faces.<a href="src/fern/faces/client.py#L64-L143">create_face</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new face that has not been discovered by facial recognition. The content of the bounding box is considered a face.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.faces.create_face(
    asset_id="assetId",
    height=1,
    image_height=1,
    image_width=1,
    person_id="personId",
    width=1,
    x=1,
    y=1,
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

**asset_id:** `str` — Asset ID
    
</dd>
</dl>

<dl>
<dd>

**height:** `int` — Face bounding box height
    
</dd>
</dl>

<dl>
<dd>

**image_height:** `int` — Image height in pixels
    
</dd>
</dl>

<dl>
<dd>

**image_width:** `int` — Image width in pixels
    
</dd>
</dl>

<dl>
<dd>

**person_id:** `str` — Person ID
    
</dd>
</dl>

<dl>
<dd>

**width:** `int` — Face bounding box width
    
</dd>
</dl>

<dl>
<dd>

**x:** `int` — Face bounding box X coordinate
    
</dd>
</dl>

<dl>
<dd>

**y:** `int` — Face bounding box Y coordinate
    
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

<details><summary><code>client.faces.<a href="src/fern/faces/client.py#L145-L180">reassign_faces_by_id</a>(...) -> PersonResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-assign the face provided in the body to the person identified by the id in the path parameter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.faces.reassign_faces_by_id(
    id_path_param="id",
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

**id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Face ID
    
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

<details><summary><code>client.faces.<a href="src/fern/faces/client.py#L182-L214">delete_face</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a face identified by the id. Optionally can be force deleted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.faces.delete_face(
    id="id",
    force=True,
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

**force:** `bool` — Force delete even if person has other faces
    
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

## Jobs
<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L33-L58">get_queues_legacy</a>() -> QueuesResponseLegacyDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the counts of the current queue, as well as the current status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.jobs.get_queues_legacy()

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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L60-L88">create_job</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run a specific job. Most jobs are queued automatically, but this endpoint allows for manual creation of a handful of jobs, including various cleanup tasks, as well as creating a new database backup.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ManualJobName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.jobs.create_job(
    name=ManualJobName.PERSON_CLEANUP,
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

**name:** `ManualJobName` 
    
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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L90-L134">run_queue_command_legacy</a>(...) -> QueueResponseLegacyDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queue all assets for a specific job type. Defaults to only queueing assets that have not yet been processed, but the force command can be used to re-process all assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, QueueName, QueueCommand
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.jobs.run_queue_command_legacy(
    name=QueueName.THUMBNAIL_GENERATION,
    command=QueueCommand.START,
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

**name:** `QueueName` 
    
</dd>
</dl>

<dl>
<dd>

**command:** `QueueCommand` 
    
</dd>
</dl>

<dl>
<dd>

**force:** `typing.Optional[bool]` — Force the command execution (if applicable)
    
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

## Libraries
<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L31-L58">get_all_libraries</a>() -> typing.List[LibraryResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of external libraries.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.get_all_libraries()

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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L60-L113">create_library</a>(...) -> LibraryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new external library.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.create_library(
    owner_id="ownerId",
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

**owner_id:** `str` — Owner user ID
    
</dd>
</dl>

<dl>
<dd>

**exclusion_patterns:** `typing.Optional[typing.List[str]]` — Exclusion patterns (max 128)
    
</dd>
</dl>

<dl>
<dd>

**import_paths:** `typing.Optional[typing.List[str]]` — Import paths (max 128)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Library name
    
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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L115-L144">get_library</a>(...) -> LibraryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve an external library by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.get_library(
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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L146-L198">update_library</a>(...) -> LibraryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing external library.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.update_library(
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

**exclusion_patterns:** `typing.Optional[typing.List[str]]` — Exclusion patterns (max 128)
    
</dd>
</dl>

<dl>
<dd>

**import_paths:** `typing.Optional[typing.List[str]]` — Import paths (max 128)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Library name
    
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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L200-L228">delete_library</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an external library by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.delete_library(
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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L230-L258">scan_library</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queue a scan for the external library to find and import new assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.scan_library(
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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L260-L291">get_library_statistics</a>(...) -> LibraryStatsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve statistics for a specific external library, including number of videos, images, and storage usage.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.get_library_statistics(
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

<details><summary><code>client.libraries.<a href="src/fern/libraries/client.py#L293-L337">validate</a>(...) -> ValidateLibraryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate the settings of an external library.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.libraries.validate(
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

**exclusion_patterns:** `typing.Optional[typing.List[str]]` — Exclusion patterns (max 128)
    
</dd>
</dl>

<dl>
<dd>

**import_paths:** `typing.Optional[typing.List[str]]` — Import paths to validate (max 128)
    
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

## Map
<details><summary><code>client.map_.<a href="src/fern/map_/client.py#L28-L98">get_map_markers</a>(...) -> typing.List[MapMarkerResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of latitude and longitude coordinates for every asset with location data.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.map_.get_map_markers(
    file_created_after=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    file_created_before=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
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

**file_created_after:** `typing.Optional[datetime.datetime]` — Filter assets created after this date
    
</dd>
</dl>

<dl>
<dd>

**file_created_before:** `typing.Optional[datetime.datetime]` — Filter assets created before this date
    
</dd>
</dl>

<dl>
<dd>

**is_archived:** `typing.Optional[bool]` — Filter by archived status
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**with_partners:** `typing.Optional[bool]` — Include partner assets
    
</dd>
</dl>

<dl>
<dd>

**with_shared_albums:** `typing.Optional[bool]` — Include shared album assets
    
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

<details><summary><code>client.map_.<a href="src/fern/map_/client.py#L100-L136">reverse_geocode</a>(...) -> typing.List[MapReverseGeocodeResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve location information (e.g., city, country) for given latitude and longitude coordinates.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.map_.reverse_geocode(
    lat=1.1,
    lon=1.1,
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

**lat:** `float` — Latitude (-90 to 90)
    
</dd>
</dl>

<dl>
<dd>

**lon:** `float` — Longitude (-180 to 180)
    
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

## Memories
<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L35-L115">search_memories</a>(...) -> typing.List[MemoryResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of memories. Memories are sorted descending by creation date by default, although they can also be sorted in ascending order, or randomly.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.search_memories(
    for_=datetime.date.fromisoformat("2024-01-01"),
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

**for:** `typing.Optional[datetime.date]` — Filter by date
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Memory ID
    
</dd>
</dl>

<dl>
<dd>

**is_saved:** `typing.Optional[bool]` — Filter by saved status
    
</dd>
</dl>

<dl>
<dd>

**is_trashed:** `typing.Optional[bool]` — Include trashed memories
    
</dd>
</dl>

<dl>
<dd>

**is_upcoming:** `typing.Optional[bool]` — Filter by memories that have not been shown yet
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[MemorySearchOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of memories to return
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[MemoryType]` 
    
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L117-L196">create_memory</a>(...) -> MemoryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new memory by providing a name, description, and a list of asset IDs to include in the memory.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MemoryDataDto, MemoryType
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.create_memory(
    data=MemoryDataDto(
        year=1,
    ),
    memory_at=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    type=MemoryType.ON_THIS_DAY,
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

**data:** `MemoryDataDto` 
    
</dd>
</dl>

<dl>
<dd>

**memory_at:** `datetime.datetime` — Memory date
    
</dd>
</dl>

<dl>
<dd>

**type:** `MemoryType` 
    
</dd>
</dl>

<dl>
<dd>

**asset_ids:** `typing.Optional[typing.List[str]]` — Asset IDs to associate with memory
    
</dd>
</dl>

<dl>
<dd>

**hide_at:** `typing.Optional[datetime.datetime]` — Date when memory should be hidden
    
</dd>
</dl>

<dl>
<dd>

**is_saved:** `typing.Optional[bool]` — Is memory saved
    
</dd>
</dl>

<dl>
<dd>

**seen_at:** `typing.Optional[datetime.datetime]` — Date when memory was seen
    
</dd>
</dl>

<dl>
<dd>

**show_at:** `typing.Optional[datetime.datetime]` — Date when memory should be shown
    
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L198-L278">statistics</a>(...) -> MemoryStatisticsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve statistics about memories, such as total count and other relevant metrics.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.statistics(
    for_=datetime.date.fromisoformat("2024-01-01"),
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

**for:** `typing.Optional[datetime.date]` — Filter by date
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Memory ID
    
</dd>
</dl>

<dl>
<dd>

**is_saved:** `typing.Optional[bool]` — Filter by saved status
    
</dd>
</dl>

<dl>
<dd>

**is_trashed:** `typing.Optional[bool]` — Include trashed memories
    
</dd>
</dl>

<dl>
<dd>

**is_upcoming:** `typing.Optional[bool]` — Filter by memories that have not been shown yet
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[MemorySearchOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of memories to return
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[MemoryType]` 
    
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L280-L309">get_memory</a>(...) -> MemoryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific memory by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.get_memory(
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L311-L359">update_memory</a>(...) -> MemoryResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing memory by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.update_memory(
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

**is_saved:** `typing.Optional[bool]` — Is memory saved
    
</dd>
</dl>

<dl>
<dd>

**memory_at:** `typing.Optional[datetime.datetime]` — Memory date
    
</dd>
</dl>

<dl>
<dd>

**seen_at:** `typing.Optional[datetime.datetime]` — Date when memory was seen
    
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L361-L389">delete_memory</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific memory by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.delete_memory(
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L391-L426">add_memory_assets</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a list of asset IDs to a specific memory.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.add_memory_assets(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.memories.<a href="src/fern/memories/client.py#L428-L463">remove_memory_assets</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a list of asset IDs from a specific memory.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memories.remove_memory_assets(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BulkIdsDto` 
    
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

## Notifications
<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L32-L77">get_notifications</a>(...) -> typing.List[NotificationDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of notifications.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.get_notifications()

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

**id:** `typing.Optional[str]` — Filter by notification ID
    
</dd>
</dl>

<dl>
<dd>

**level:** `typing.Optional[NotificationLevel]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[NotificationType]` 
    
</dd>
</dl>

<dl>
<dd>

**unread:** `typing.Optional[bool]` — Filter by unread status
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L79-L117">update_notifications</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a list of notifications. Allows to bulk-set the read status of notifications.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.update_notifications(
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

**ids:** `typing.List[str]` — Notification IDs to update
    
</dd>
</dl>

<dl>
<dd>

**read_at:** `typing.Optional[datetime.datetime]` — Date when notifications were read
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L119-L150">delete_notifications</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a list of notifications at once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.delete_notifications(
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

**ids:** `typing.List[str]` — Notification IDs to delete
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L152-L181">get_notification</a>(...) -> NotificationDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific notification identified by id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.get_notification(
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L183-L221">update_notification</a>(...) -> NotificationDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a specific notification to set its read status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.update_notification(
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

**read_at:** `typing.Optional[datetime.datetime]` — Date when notification was read
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L223-L251">delete_notification</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific notification.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.delete_notification(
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

## Partners
<details><summary><code>client.partners.<a href="src/fern/partners/client.py#L30-L61">get_partners</a>(...) -> typing.List[PartnerResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of partners with whom assets are shared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PartnerDirection
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.partners.get_partners(
    direction=PartnerDirection.SHARED_BY,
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

**direction:** `PartnerDirection` 
    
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

<details><summary><code>client.partners.<a href="src/fern/partners/client.py#L63-L95">create_partner</a>(...) -> PartnerResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new partner to share assets with.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.partners.create_partner(
    shared_with_id="sharedWithId",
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

**shared_with_id:** `str` — User ID to share with
    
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

<details><summary><code>client.partners.<a href="src/fern/partners/client.py#L97-L128">create_partner_deprecated</a>(...) -> PartnerResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new partner to share assets with.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.partners.create_partner_deprecated(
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

<details><summary><code>client.partners.<a href="src/fern/partners/client.py#L130-L165">update_partner</a>(...) -> PartnerResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Specify whether a partner's assets should appear in the user's timeline.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.partners.update_partner(
    id="id",
    in_timeline=True,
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

**in_timeline:** `bool` — Show partner assets in timeline
    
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

<details><summary><code>client.partners.<a href="src/fern/partners/client.py#L167-L195">remove_partner</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stop sharing assets with a partner.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.partners.remove_partner(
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

## People
<details><summary><code>client.people.<a href="src/fern/people/client.py#L35-L91">get_all_people</a>(...) -> PeopleResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of all people.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.get_all_people()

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

**closest_asset_id:** `typing.Optional[str]` — Closest asset ID for similarity search
    
</dd>
</dl>

<dl>
<dd>

**closest_person_id:** `typing.Optional[str]` — Closest person ID for similarity search
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number for pagination
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of items per page
    
</dd>
</dl>

<dl>
<dd>

**with_hidden:** `typing.Optional[bool]` — Include hidden people
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L93-L149">create_person</a>(...) -> PersonResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new person that can have multiple faces assigned to them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.create_person()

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

**birth_date:** `typing.Optional[datetime.date]` — Person date of birth
    
</dd>
</dl>

<dl>
<dd>

**color:** `typing.Optional[str]` — Person color (hex)
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Mark as favorite
    
</dd>
</dl>

<dl>
<dd>

**is_hidden:** `typing.Optional[bool]` — Person visibility (hidden)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Person name
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L151-L187">update_people</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk update multiple people at once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PeopleUpdateItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.update_people(
    people=[
        PeopleUpdateItem(
            id="id",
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

**people:** `typing.List[PeopleUpdateItem]` — People to update
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L189-L220">delete_people</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk delete a list of people at once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.delete_people(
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

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L222-L254">merge_people</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Merge an ordered list of people together into a single person. The final name and birth date are always the first defined value, following the order. Also automatically merges people for other users in the cluster group, skipping people that would result in overriding a previously set name or birth date.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.merge_people(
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

**request:** `MergePersonDto` 
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L256-L285">get_person</a>(...) -> PersonResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a person by id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.get_person(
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L287-L354">update_person</a>(...) -> PersonResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an individual person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.update_person(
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

**birth_date:** `typing.Optional[datetime.date]` — Person date of birth
    
</dd>
</dl>

<dl>
<dd>

**color:** `typing.Optional[str]` — Person color (hex)
    
</dd>
</dl>

<dl>
<dd>

**feature_face_asset_id:** `typing.Optional[str]` — Asset ID used for feature face thumbnail
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Mark as favorite
    
</dd>
</dl>

<dl>
<dd>

**is_hidden:** `typing.Optional[bool]` — Person visibility (hidden)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Person name
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L356-L384">delete_person</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an individual person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.delete_person(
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L386-L421">merge_person_legacy</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Merge a list of people into the person specified in the path parameter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.merge_person_legacy(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `MergePersonDto` 
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L423-L467">reassign_faces</a>(...) -> typing.List[PersonResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk reassign a list of faces to a different person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetFaceUpdateItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.reassign_faces(
    id="id",
    data=[
        AssetFaceUpdateItem(
            asset_id="assetId",
            person_id="personId",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.List[AssetFaceUpdateItem]` — Face update items
    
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L469-L500">get_person_statistics</a>(...) -> PersonStatisticsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve statistics about a specific person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.people.get_person_statistics(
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

<details><summary><code>client.people.<a href="src/fern/people/client.py#L502-L521">get_person_thumbnail</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the thumbnail file for a person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.people.get_person_thumbnail(...)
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

## Plugins
<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L30-L87">search_plugins</a>(...) -> typing.List[PluginResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of plugins available to the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.search_plugins()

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

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Whether the plugin is enabled
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Plugin ID
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L89-L162">search_plugin_methods</a>(...) -> typing.List[PluginMethodResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of plugin methods
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.search_plugin_methods()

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

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Whether the plugin method is enabled
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Plugin method ID
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**plugin_name:** `typing.Optional[str]` — Plugin name
    
</dd>
</dl>

<dl>
<dd>

**plugin_version:** `typing.Optional[str]` — Plugin version
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**trigger:** `typing.Optional[WorkflowTrigger]` — Workflow trigger
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[WorkflowType]` — Workflow types
    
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L164-L191">search_plugin_templates</a>() -> typing.List[PluginTemplateResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve workflow templates provided by installed plugins
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.search_plugin_templates()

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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L193-L222">get_plugin</a>(...) -> PluginResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about a specific plugin by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.get_plugin(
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

## Config (public)
<details><summary><code>client.config_public.<a href="src/fern/config_public/client.py#L26-L51">get_public_config</a>() -> PublicConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the system configuration properties that are visible to everyone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_public.get_public_config()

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

<details><summary><code>client.config_public.<a href="src/fern/config_public/client.py#L53-L78">get_public_config_defaults</a>() -> PublicConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the default value of the configuration properties that are visible to everyone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.config_public.get_public_config_defaults()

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

## Queues
<details><summary><code>client.queues.<a href="src/fern/queues/client.py#L32-L57">get_queues</a>() -> typing.List[QueueResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of queues.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.queues.get_queues()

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

<details><summary><code>client.queues.<a href="src/fern/queues/client.py#L59-L90">get_queue</a>(...) -> QueueResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a specific queue by its name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, QueueName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.queues.get_queue(
    name=QueueName.THUMBNAIL_GENERATION,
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

**name:** `QueueName` 
    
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

<details><summary><code>client.queues.<a href="src/fern/queues/client.py#L92-L130">update_queue</a>(...) -> QueueResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the paused status of a specific queue.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, QueueName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.queues.update_queue(
    name=QueueName.THUMBNAIL_GENERATION,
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

**name:** `QueueName` 
    
</dd>
</dl>

<dl>
<dd>

**is_paused:** `typing.Optional[bool]` — Whether to pause the queue
    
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

<details><summary><code>client.queues.<a href="src/fern/queues/client.py#L132-L170">get_queue_jobs</a>(...) -> typing.List[QueueJobResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of queue jobs from the specified queue.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, QueueName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.queues.get_queue_jobs(
    name=QueueName.THUMBNAIL_GENERATION,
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

**name:** `QueueName` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]]` — Filter jobs by status
    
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

<details><summary><code>client.queues.<a href="src/fern/queues/client.py#L172-L209">empty_queue</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes all jobs from the specified queue.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, QueueName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.queues.empty_queue(
    name=QueueName.THUMBNAIL_GENERATION,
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

**name:** `QueueName` 
    
</dd>
</dl>

<dl>
<dd>

**failed:** `typing.Optional[bool]` — If true, will also remove failed jobs from the queue.
    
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

## Search
<details><summary><code>client.search.<a href="src/fern/search/client.py#L41-L68">get_assets_by_city</a>() -> typing.List[AssetResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of assets with each asset belonging to a different city. This endpoint is used on the places pages to show a single thumbnail for each city the user has assets in.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.get_assets_by_city()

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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L70-L97">get_explore_data</a>() -> typing.List[SearchExploreResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve data for the explore section, such as popular people and places.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.get_explore_data()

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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L99-L310">large_assets</a>(...) -> typing.List[AssetResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search for assets that are considered large based on specified criteria.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.large_assets(
    created_after=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    created_before=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    taken_after=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    taken_before=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    trashed_after=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    trashed_before=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    updated_after=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    updated_before=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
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

**album_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by album IDs
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — Filter by city name
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` — Filter by country name
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[datetime.datetime]` — Filter by creation date (after)
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[datetime.datetime]` — Filter by creation date (before)
    
</dd>
</dl>

<dl>
<dd>

**is_encoded:** `typing.Optional[bool]` — Filter by encoded status
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_motion:** `typing.Optional[bool]` — Filter by motion photo status
    
</dd>
</dl>

<dl>
<dd>

**is_not_in_album:** `typing.Optional[bool]` — Filter assets not in any album
    
</dd>
</dl>

<dl>
<dd>

**is_offline:** `typing.Optional[bool]` — Filter by offline status
    
</dd>
</dl>

<dl>
<dd>

**lens_model:** `typing.Optional[str]` — Filter by lens model
    
</dd>
</dl>

<dl>
<dd>

**library_id:** `typing.Optional[str]` — Library ID to filter by
    
</dd>
</dl>

<dl>
<dd>

**make:** `typing.Optional[str]` — Filter by camera make
    
</dd>
</dl>

<dl>
<dd>

**min_file_size:** `typing.Optional[int]` — Minimum file size in bytes
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Filter by camera model
    
</dd>
</dl>

<dl>
<dd>

**ocr:** `typing.Optional[str]` — Filter by OCR text content
    
</dd>
</dl>

<dl>
<dd>

**person_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by person IDs
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Filter by rating [1-5], or null for unrated
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of results to return
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — Filter by state/province name
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.List[str]]` — Filter by tag IDs
    
</dd>
</dl>

<dl>
<dd>

**taken_after:** `typing.Optional[datetime.datetime]` — Filter by taken date (after)
    
</dd>
</dl>

<dl>
<dd>

**taken_before:** `typing.Optional[datetime.datetime]` — Filter by taken date (before)
    
</dd>
</dl>

<dl>
<dd>

**trashed_after:** `typing.Optional[datetime.datetime]` — Filter by trash date (after)
    
</dd>
</dl>

<dl>
<dd>

**trashed_before:** `typing.Optional[datetime.datetime]` — Filter by trash date (before)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AssetTypeEnum]` 
    
</dd>
</dl>

<dl>
<dd>

**updated_after:** `typing.Optional[datetime.datetime]` — Filter by update date (after)
    
</dd>
</dl>

<dl>
<dd>

**updated_before:** `typing.Optional[datetime.datetime]` — Filter by update date (before)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**with_deleted:** `typing.Optional[bool]` — Include deleted assets
    
</dd>
</dl>

<dl>
<dd>

**with_exif:** `typing.Optional[bool]` — Include EXIF data in response
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L312-L572">assets</a>(...) -> SearchResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search for assets based on various metadata criteria.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.assets()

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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**album_ids:** `typing.Optional[typing.List[str]]` — Filter by album IDs
    
</dd>
</dl>

<dl>
<dd>

**checksum:** `typing.Optional[str]` — Filter by file checksum
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — Filter by city name
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` — Filter by country name
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[datetime.datetime]` — Filter by creation date (after)
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[datetime.datetime]` — Filter by creation date (before)
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for the next page of results
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Filter by description text
    
</dd>
</dl>

<dl>
<dd>

**encoded_video_path:** `typing.Optional[str]` — Filter by encoded video file path
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[SearchFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Filter by asset ID
    
</dd>
</dl>

<dl>
<dd>

**is_encoded:** `typing.Optional[bool]` — Filter by encoded status
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_motion:** `typing.Optional[bool]` — Filter by motion photo status
    
</dd>
</dl>

<dl>
<dd>

**is_not_in_album:** `typing.Optional[bool]` — Filter assets not in any album
    
</dd>
</dl>

<dl>
<dd>

**is_offline:** `typing.Optional[bool]` — Filter by offline status
    
</dd>
</dl>

<dl>
<dd>

**lens_model:** `typing.Optional[str]` — Filter by lens model
    
</dd>
</dl>

<dl>
<dd>

**library_id:** `typing.Optional[str]` — Library ID to filter by
    
</dd>
</dl>

<dl>
<dd>

**make:** `typing.Optional[str]` — Filter by camera make
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Filter by camera model
    
</dd>
</dl>

<dl>
<dd>

**ocr:** `typing.Optional[str]` — Filter by OCR text content
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[AssetOrder]` — Sort order
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[SearchOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**original_file_name:** `typing.Optional[str]` — Filter by original file name
    
</dd>
</dl>

<dl>
<dd>

**original_path:** `typing.Optional[str]` — Filter by original file path
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number
    
</dd>
</dl>

<dl>
<dd>

**person_ids:** `typing.Optional[typing.List[str]]` — Filter by person IDs
    
</dd>
</dl>

<dl>
<dd>

**preview_path:** `typing.Optional[str]` — Filter by preview file path
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Filter by rating [1-5], or null for unrated
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of results to return
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — Filter by state/province name
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.List[str]]` — Filter by tag IDs
    
</dd>
</dl>

<dl>
<dd>

**taken_after:** `typing.Optional[datetime.datetime]` — Filter by taken date (after)
    
</dd>
</dl>

<dl>
<dd>

**taken_before:** `typing.Optional[datetime.datetime]` — Filter by taken date (before)
    
</dd>
</dl>

<dl>
<dd>

**thumbnail_path:** `typing.Optional[str]` — Filter by thumbnail file path
    
</dd>
</dl>

<dl>
<dd>

**trashed_after:** `typing.Optional[datetime.datetime]` — Filter by trash date (after)
    
</dd>
</dl>

<dl>
<dd>

**trashed_before:** `typing.Optional[datetime.datetime]` — Filter by trash date (before)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AssetTypeEnum]` 
    
</dd>
</dl>

<dl>
<dd>

**updated_after:** `typing.Optional[datetime.datetime]` — Filter by update date (after)
    
</dd>
</dl>

<dl>
<dd>

**updated_before:** `typing.Optional[datetime.datetime]` — Filter by update date (before)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**with_deleted:** `typing.Optional[bool]` — Include deleted assets
    
</dd>
</dl>

<dl>
<dd>

**with_exif:** `typing.Optional[bool]` — Include EXIF data in response
    
</dd>
</dl>

<dl>
<dd>

**with_people:** `typing.Optional[bool]` — Include people data in response
    
</dd>
</dl>

<dl>
<dd>

**with_stacked:** `typing.Optional[bool]` — Include stacked assets
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L574-L613">person</a>(...) -> typing.List[PersonResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search for people by name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.person(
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

**name:** `str` — Person name to search for
    
</dd>
</dl>

<dl>
<dd>

**with_hidden:** `typing.Optional[bool]` — Include hidden people
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L615-L647">places</a>(...) -> typing.List[PlacesResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search for places by name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.places(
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

**name:** `str` — Place name to search for
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L649-L842">random</a>(...) -> typing.List[AssetResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a random selection of assets based on the provided criteria.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.random()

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

**album_ids:** `typing.Optional[typing.List[str]]` — Filter by album IDs
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — Filter by city name
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` — Filter by country name
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[datetime.datetime]` — Filter by creation date (after)
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[datetime.datetime]` — Filter by creation date (before)
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[SearchFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**is_encoded:** `typing.Optional[bool]` — Filter by encoded status
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_motion:** `typing.Optional[bool]` — Filter by motion photo status
    
</dd>
</dl>

<dl>
<dd>

**is_not_in_album:** `typing.Optional[bool]` — Filter assets not in any album
    
</dd>
</dl>

<dl>
<dd>

**is_offline:** `typing.Optional[bool]` — Filter by offline status
    
</dd>
</dl>

<dl>
<dd>

**lens_model:** `typing.Optional[str]` — Filter by lens model
    
</dd>
</dl>

<dl>
<dd>

**library_id:** `typing.Optional[str]` — Library ID to filter by
    
</dd>
</dl>

<dl>
<dd>

**make:** `typing.Optional[str]` — Filter by camera make
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Filter by camera model
    
</dd>
</dl>

<dl>
<dd>

**ocr:** `typing.Optional[str]` — Filter by OCR text content
    
</dd>
</dl>

<dl>
<dd>

**person_ids:** `typing.Optional[typing.List[str]]` — Filter by person IDs
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Filter by rating [1-5], or null for unrated
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of results to return
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — Filter by state/province name
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.List[str]]` — Filter by tag IDs
    
</dd>
</dl>

<dl>
<dd>

**taken_after:** `typing.Optional[datetime.datetime]` — Filter by taken date (after)
    
</dd>
</dl>

<dl>
<dd>

**taken_before:** `typing.Optional[datetime.datetime]` — Filter by taken date (before)
    
</dd>
</dl>

<dl>
<dd>

**trashed_after:** `typing.Optional[datetime.datetime]` — Filter by trash date (after)
    
</dd>
</dl>

<dl>
<dd>

**trashed_before:** `typing.Optional[datetime.datetime]` — Filter by trash date (before)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AssetTypeEnum]` 
    
</dd>
</dl>

<dl>
<dd>

**updated_after:** `typing.Optional[datetime.datetime]` — Filter by update date (after)
    
</dd>
</dl>

<dl>
<dd>

**updated_before:** `typing.Optional[datetime.datetime]` — Filter by update date (before)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**with_deleted:** `typing.Optional[bool]` — Include deleted assets
    
</dd>
</dl>

<dl>
<dd>

**with_exif:** `typing.Optional[bool]` — Include EXIF data in response
    
</dd>
</dl>

<dl>
<dd>

**with_people:** `typing.Optional[bool]` — Include people data in response
    
</dd>
</dl>

<dl>
<dd>

**with_stacked:** `typing.Optional[bool]` — Include stacked assets
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L844-L1047">smart</a>(...) -> SearchResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Perform a smart search for assets by using machine learning vectors to determine relevance.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.smart()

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

**album_ids:** `typing.Optional[typing.List[str]]` — Filter by album IDs
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — Filter by city name
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` — Filter by country name
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[datetime.datetime]` — Filter by creation date (after)
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[datetime.datetime]` — Filter by creation date (before)
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[SearchFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**is_encoded:** `typing.Optional[bool]` — Filter by encoded status
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_motion:** `typing.Optional[bool]` — Filter by motion photo status
    
</dd>
</dl>

<dl>
<dd>

**is_not_in_album:** `typing.Optional[bool]` — Filter assets not in any album
    
</dd>
</dl>

<dl>
<dd>

**is_offline:** `typing.Optional[bool]` — Filter by offline status
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[str]` — Search language code
    
</dd>
</dl>

<dl>
<dd>

**lens_model:** `typing.Optional[str]` — Filter by lens model
    
</dd>
</dl>

<dl>
<dd>

**library_id:** `typing.Optional[str]` — Library ID to filter by
    
</dd>
</dl>

<dl>
<dd>

**make:** `typing.Optional[str]` — Filter by camera make
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Filter by camera model
    
</dd>
</dl>

<dl>
<dd>

**ocr:** `typing.Optional[str]` — Filter by OCR text content
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number
    
</dd>
</dl>

<dl>
<dd>

**person_ids:** `typing.Optional[typing.List[str]]` — Filter by person IDs
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — Natural language search query
    
</dd>
</dl>

<dl>
<dd>

**query_asset_id:** `typing.Optional[str]` — Asset ID to use as search reference
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Filter by rating [1-5], or null for unrated
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Number of results to return
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — Filter by state/province name
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.List[str]]` — Filter by tag IDs
    
</dd>
</dl>

<dl>
<dd>

**taken_after:** `typing.Optional[datetime.datetime]` — Filter by taken date (after)
    
</dd>
</dl>

<dl>
<dd>

**taken_before:** `typing.Optional[datetime.datetime]` — Filter by taken date (before)
    
</dd>
</dl>

<dl>
<dd>

**trashed_after:** `typing.Optional[datetime.datetime]` — Filter by trash date (after)
    
</dd>
</dl>

<dl>
<dd>

**trashed_before:** `typing.Optional[datetime.datetime]` — Filter by trash date (before)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AssetTypeEnum]` 
    
</dd>
</dl>

<dl>
<dd>

**updated_after:** `typing.Optional[datetime.datetime]` — Filter by update date (after)
    
</dd>
</dl>

<dl>
<dd>

**updated_before:** `typing.Optional[datetime.datetime]` — Filter by update date (before)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**with_deleted:** `typing.Optional[bool]` — Include deleted assets
    
</dd>
</dl>

<dl>
<dd>

**with_exif:** `typing.Optional[bool]` — Include EXIF data in response
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L1049-L1222">asset_statistics</a>(...) -> SearchStatisticsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve statistical data about assets based on search criteria, such as the total matching count.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.asset_statistics()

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

**album_ids:** `typing.Optional[typing.List[str]]` — Filter by album IDs
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — Filter by city name
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` — Filter by country name
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[datetime.datetime]` — Filter by creation date (after)
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[datetime.datetime]` — Filter by creation date (before)
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Filter by description text
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[SearchFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**is_encoded:** `typing.Optional[bool]` — Filter by encoded status
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status
    
</dd>
</dl>

<dl>
<dd>

**is_motion:** `typing.Optional[bool]` — Filter by motion photo status
    
</dd>
</dl>

<dl>
<dd>

**is_not_in_album:** `typing.Optional[bool]` — Filter assets not in any album
    
</dd>
</dl>

<dl>
<dd>

**is_offline:** `typing.Optional[bool]` — Filter by offline status
    
</dd>
</dl>

<dl>
<dd>

**lens_model:** `typing.Optional[str]` — Filter by lens model
    
</dd>
</dl>

<dl>
<dd>

**library_id:** `typing.Optional[str]` — Library ID to filter by
    
</dd>
</dl>

<dl>
<dd>

**make:** `typing.Optional[str]` — Filter by camera make
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Filter by camera model
    
</dd>
</dl>

<dl>
<dd>

**ocr:** `typing.Optional[str]` — Filter by OCR text content
    
</dd>
</dl>

<dl>
<dd>

**person_ids:** `typing.Optional[typing.List[str]]` — Filter by person IDs
    
</dd>
</dl>

<dl>
<dd>

**rating:** `typing.Optional[int]` — Filter by rating [1-5], or null for unrated
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — Filter by state/province name
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.List[str]]` — Filter by tag IDs
    
</dd>
</dl>

<dl>
<dd>

**taken_after:** `typing.Optional[datetime.datetime]` — Filter by taken date (after)
    
</dd>
</dl>

<dl>
<dd>

**taken_before:** `typing.Optional[datetime.datetime]` — Filter by taken date (before)
    
</dd>
</dl>

<dl>
<dd>

**trashed_after:** `typing.Optional[datetime.datetime]` — Filter by trash date (after)
    
</dd>
</dl>

<dl>
<dd>

**trashed_before:** `typing.Optional[datetime.datetime]` — Filter by trash date (before)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[AssetTypeEnum]` 
    
</dd>
</dl>

<dl>
<dd>

**updated_after:** `typing.Optional[datetime.datetime]` — Filter by update date (after)
    
</dd>
</dl>

<dl>
<dd>

**updated_before:** `typing.Optional[datetime.datetime]` — Filter by update date (before)
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` 
    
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

<details><summary><code>client.search.<a href="src/fern/search/client.py#L1224-L1291">get_search_suggestions</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve search suggestions based on partial input. This endpoint is used for typeahead search features.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SearchSuggestionType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.get_search_suggestions(
    type=SearchSuggestionType.COUNTRY,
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

**type:** `SearchSuggestionType` 
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` — Filter by country
    
</dd>
</dl>

<dl>
<dd>

**include_null:** `typing.Optional[bool]` — Include null values in suggestions
    
</dd>
</dl>

<dl>
<dd>

**lens_model:** `typing.Optional[str]` — Filter by lens model
    
</dd>
</dl>

<dl>
<dd>

**make:** `typing.Optional[str]` — Filter by camera make
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — Filter by camera model
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — Filter by state/province
    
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

## Server
<details><summary><code>client.server.<a href="src/fern/server/client.py#L40-L65">get_about_info</a>() -> ServerAboutResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of information about the server.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_about_info()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L67-L92">get_apk_links</a>() -> ServerApkLinksDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve links to the APKs for the current server version.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_apk_links()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L94-L119">get_server_config</a>() -> ServerConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current server configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_server_config()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L121-L146">get_server_features</a>() -> ServerFeaturesDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve available features supported by this server.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_server_features()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L148-L173">get_server_license</a>() -> LicenseResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about whether the server currently has a product key registered.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_server_license()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L175-L213">set_server_license</a>(...) -> LicenseResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate and set the server product key if successful.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.set_server_license(
    activation_key="activationKey",
    license_key="licenseKey",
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

**request:** `LicenseKeyDto` 
    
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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L215-L239">delete_server_license</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the currently set server product key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.delete_server_license()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L241-L268">get_supported_media_types</a>() -> ServerMediaTypesResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all media types supported by the server.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_supported_media_types()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L270-L295">ping_server</a>() -> ServerPingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pong
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.ping_server()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L297-L324">get_server_statistics</a>() -> ServerStatsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve statistics about the entire Immich instance such as asset counts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_server_statistics()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L326-L351">get_storage</a>() -> ServerStorageResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current storage utilization information of the server.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_storage()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L353-L380">get_server_version</a>() -> ServerVersionResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current server version in semantic versioning (semver) format.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_server_version()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L382-L409">get_version_check</a>() -> VersionCheckStateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about the last time the version check ran.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_version_check()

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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L411-L438">get_version_history</a>() -> typing.List[ServerVersionHistoryResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of past versions the server has been on.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.server.get_version_history()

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

## Sessions
<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L30-L57">get_sessions</a>() -> typing.List[SessionResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of sessions for the user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sessions.get_sessions()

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

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L59-L102">create_session</a>(...) -> SessionCreateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a session as a child to the current session. This endpoint is used for casting.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sessions.create_session()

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

**device_os:** `typing.Optional[str]` — Device OS
    
</dd>
</dl>

<dl>
<dd>

**device_type:** `typing.Optional[str]` — Device type
    
</dd>
</dl>

<dl>
<dd>

**duration:** `typing.Optional[int]` — Session duration in seconds
    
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

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L104-L128">delete_all_sessions</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete all sessions for the user. This will not delete the current session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sessions.delete_all_sessions()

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

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L130-L170">update_session</a>(...) -> SessionResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a specific session identified by id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sessions.update_session(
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

**is_pending_sync_reset:** `typing.Optional[bool]` — Reset pending sync state
    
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

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L172-L200">delete_session</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific session by id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sessions.delete_session(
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

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L202-L230">lock_session</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lock a specific session by id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sessions.lock_session(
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

## Shared links
<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L32-L69">get_all_shared_links</a>(...) -> typing.List[SharedLinkResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of all shared links.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.get_all_shared_links()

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

**album_id:** `typing.Optional[str]` — Filter by album ID
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Filter by shared link ID
    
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L71-L153">create_shared_link</a>(...) -> SharedLinkResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new shared link.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SharedLinkType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.create_shared_link(
    type=SharedLinkType.ALBUM,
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

**type:** `SharedLinkType` 
    
</dd>
</dl>

<dl>
<dd>

**album_id:** `typing.Optional[str]` — Album ID (for album sharing)
    
</dd>
</dl>

<dl>
<dd>

**allow_download:** `typing.Optional[bool]` — Allow downloads
    
</dd>
</dl>

<dl>
<dd>

**allow_upload:** `typing.Optional[bool]` — Allow uploads
    
</dd>
</dl>

<dl>
<dd>

**asset_ids:** `typing.Optional[typing.List[str]]` — Asset IDs (for individual assets)
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Link description
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` — Expiration date
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — Link password
    
</dd>
</dl>

<dl>
<dd>

**show_metadata:** `typing.Optional[bool]` — Show metadata
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Custom URL slug
    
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L155-L198">shared_link_login</a>(...) -> SharedLinkResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Login to a password protected shared link
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.shared_link_login(
    password="password",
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

**password:** `str` — Shared link password
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L200-L235">get_my_shared_link</a>(...) -> SharedLinkResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current shared link associated with authentication method.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.get_my_shared_link()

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

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L237-L268">get_shared_link_by_id</a>(...) -> SharedLinkResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific shared link by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.get_shared_link_by_id(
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L270-L298">remove_shared_link</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific shared link by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.remove_shared_link(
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L300-L372">update_shared_link</a>(...) -> SharedLinkResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing shared link by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.update_shared_link(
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

**allow_download:** `typing.Optional[bool]` — Allow downloads
    
</dd>
</dl>

<dl>
<dd>

**allow_upload:** `typing.Optional[bool]` — Allow uploads
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Link description
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` — Expiration date
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — Link password
    
</dd>
</dl>

<dl>
<dd>

**show_metadata:** `typing.Optional[bool]` — Show metadata
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Custom URL slug
    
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L374-L409">add_shared_link_assets</a>(...) -> typing.List[AssetIdsResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add assets to a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.add_shared_link_assets(
    id="id",
    asset_ids=[
        "assetIds"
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AssetIdsDto` 
    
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

<details><summary><code>client.shared_links.<a href="src/fern/shared_links/client.py#L411-L446">remove_shared_link_assets</a>(...) -> typing.List[AssetIdsResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove assets from a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shared_links.remove_shared_link_assets(
    id="id",
    asset_ids=[
        "assetIds"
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AssetIdsDto` 
    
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

## Stacks
<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L29-L59">search_stacks</a>(...) -> typing.List[StackResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of stacks.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.search_stacks()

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

**primary_asset_id:** `typing.Optional[str]` — Filter by primary asset ID
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L61-L93">create_stack</a>(...) -> StackResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new stack by providing a name and a list of asset IDs to include in the stack. If any of the provided asset IDs are primary assets of an existing stack, the existing stack will be merged into the newly created stack.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.create_stack(
    asset_ids=[
        "assetIds"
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

**asset_ids:** `typing.List[str]` — Asset IDs (first becomes primary, min 2)
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L95-L126">delete_stacks</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete multiple stacks by providing a list of stack IDs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.delete_stacks(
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

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L128-L157">get_stack</a>(...) -> StackResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific stack by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.get_stack(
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L159-L199">update_stack</a>(...) -> StackResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing stack by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.update_stack(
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

**primary_asset_id:** `typing.Optional[str]` — Primary asset ID
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L201-L229">delete_stack</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific stack by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.delete_stack(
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L231-L264">remove_asset_from_stack</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a specific asset from a stack by providing the stack ID and asset ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stacks.remove_asset_from_stack(
    id="id",
    asset_id="assetId",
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

**asset_id:** `str` 
    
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

## Sync
<details><summary><code>client.sync.<a href="src/fern/sync/client.py#L31-L56">get_sync_ack</a>() -> typing.List[SyncAckDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the synchronization acknowledgments for the current session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync.get_sync_ack()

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

<details><summary><code>client.sync.<a href="src/fern/sync/client.py#L58-L89">send_sync_ack</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a list of synchronization acknowledgements to confirm that the latest changes have been received.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync.send_sync_ack(
    acks=[
        "acks"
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

**acks:** `typing.List[str]` — Acknowledgment IDs (max 1000)
    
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

<details><summary><code>client.sync.<a href="src/fern/sync/client.py#L91-L123">delete_sync_ack</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete specific synchronization acknowledgments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync.delete_sync_ack()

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

**types:** `typing.Optional[typing.List[SyncEntityType]]` — Sync entity types to delete acks for
    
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

<details><summary><code>client.sync.<a href="src/fern/sync/client.py#L125-L163">get_sync_stream</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a JSON lines streamed response of changes for synchronization. This endpoint is used by the mobile app to efficiently stay up to date with changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SyncRequestType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync.get_sync_stream(
    types=[
        SyncRequestType.ALBUMS_V1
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

**types:** `typing.List[SyncRequestType]` — Sync request types
    
</dd>
</dl>

<dl>
<dd>

**reset:** `typing.Optional[bool]` — Reset sync state
    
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

## System config
<details><summary><code>client.system_config.<a href="src/fern/system_config/client.py#L52-L77">get_config</a>() -> AdminConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current system configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_config.get_config()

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

<details><summary><code>client.system_config.<a href="src/fern/system_config/client.py#L79-L506">update_config</a>(...) -> AdminConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the system configuration with a new system configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AdminConfigBackupsDto, AdminConfigDatabaseBackupDto, AdminConfigFFmpegDto, TranscodeHwAccel, AudioCodec, VideoContainer, VideoCodec, CqMode, AdminConfigFFmpegRealtimeDto, ToneMapping, TranscodePolicy, AdminConfigImageDto, Colorspace, AdminConfigGeneratedFullsizeImageDto, ImageFormat, AdminConfigGeneratedImageDto, AdminConfigIntegrityChecksDto, AdminConfigIntegrityChecksumJobDto, AdminConfigIntegrityJobDto, AdminConfigJobDto, AdminConfigJobSettingsDto, AdminConfigLibraryDto, AdminConfigLibraryScanDto, AdminConfigLibraryWatchDto, AdminConfigLoggingDto, LogLevel, AdminConfigMachineLearningDto, AdminConfigMachineLearningAvailabilityChecksDto, AdminConfigClipDto, AdminConfigDuplicateDetectionDto, AdminConfigFacialRecognitionDto, AdminConfigOcrDto, AdminConfigMapDto, AdminConfigMetadataDto, AdminConfigFacesDto, AdminConfigNewVersionCheckDto, ReleaseChannel, AdminConfigNightlyTasksDto, AdminConfigNotificationsDto, AdminConfigSmtpDto, AdminConfigSmtpTransportDto, AdminConfigOAuthDto, OAuthTokenEndpointAuthMethod, AdminConfigPasswordLoginDto, AdminConfigReverseGeocodingDto, AdminConfigServerDto, AdminConfigStorageTemplateDto, AdminConfigTemplatesDto, AdminConfigTemplateEmailsDto, AdminConfigThemeDto, AdminConfigTrashDto, AdminConfigUserDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_config.update_config(
    backup=AdminConfigBackupsDto(
        database=AdminConfigDatabaseBackupDto(
            cron_expression="cronExpression",
            enabled=True,
            keep_last_amount=1,
        ),
    ),
    ffmpeg=AdminConfigFFmpegDto(
        accel=TranscodeHwAccel.NVENC,
        accel_decode=True,
        accepted_audio_codecs=[
            AudioCodec.MP3
        ],
        accepted_containers=[
            VideoContainer.MOV
        ],
        accepted_video_codecs=[
            VideoCodec.H264
        ],
        bframes=1,
        cq_mode=CqMode.AUTO,
        crf=1,
        gop_size=1,
        max_bitrate="maxBitrate",
        preferred_hw_device="preferredHwDevice",
        preset="preset",
        realtime=AdminConfigFFmpegRealtimeDto(
            enabled=True,
            resolutions=[
                1
            ],
            video_codecs=[
                VideoCodec.H264
            ],
        ),
        refs=1,
        target_audio_codec=AudioCodec.MP3,
        target_resolution="targetResolution",
        target_video_codec=VideoCodec.H264,
        temporal_aq=True,
        threads=1,
        tonemap=ToneMapping.HABLE,
        transcode=TranscodePolicy.ALL,
        two_pass=True,
    ),
    image=AdminConfigImageDto(
        colorspace=Colorspace.SRGB,
        extract_embedded=True,
        fullsize=AdminConfigGeneratedFullsizeImageDto(
            enabled=True,
            format=ImageFormat.JPEG,
            quality=1,
        ),
        preview=AdminConfigGeneratedImageDto(
            format=ImageFormat.JPEG,
            quality=1,
            size=1,
        ),
        thumbnail=AdminConfigGeneratedImageDto(
            format=ImageFormat.JPEG,
            quality=1,
            size=1,
        ),
    ),
    integrity_checks=AdminConfigIntegrityChecksDto(
        checksum_files=AdminConfigIntegrityChecksumJobDto(
            cron_expression="cronExpression",
            enabled=True,
            percentage_limit=1.1,
            time_limit=1,
        ),
        missing_files=AdminConfigIntegrityJobDto(
            cron_expression="cronExpression",
            enabled=True,
        ),
        untracked_files=AdminConfigIntegrityJobDto(
            cron_expression="cronExpression",
            enabled=True,
        ),
    ),
    job=AdminConfigJobDto(
        background_task=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        editor=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        face_detection=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        integrity_check=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        library=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        metadata_extraction=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        migration=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        notifications=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        ocr=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        search=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        sidecar=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        smart_search=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        thumbnail_generation=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        video_conversion=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
        workflow=AdminConfigJobSettingsDto(
            concurrency=1,
        ),
    ),
    library=AdminConfigLibraryDto(
        scan=AdminConfigLibraryScanDto(
            cron_expression="cronExpression",
            enabled=True,
        ),
        watch=AdminConfigLibraryWatchDto(
            enabled=True,
        ),
    ),
    logging=AdminConfigLoggingDto(
        enabled=True,
        level=LogLevel.VERBOSE,
    ),
    machine_learning=AdminConfigMachineLearningDto(
        availability_checks=AdminConfigMachineLearningAvailabilityChecksDto(
            enabled=True,
            interval=1,
            timeout=1,
        ),
        clip=AdminConfigClipDto(
            enabled=True,
            model_name="modelName",
        ),
        duplicate_detection=AdminConfigDuplicateDetectionDto(
            enabled=True,
            max_distance=1.1,
        ),
        enabled=True,
        facial_recognition=AdminConfigFacialRecognitionDto(
            enabled=True,
            max_distance=1.1,
            min_faces=1,
            min_score=1.1,
            model_name="modelName",
        ),
        ocr=AdminConfigOcrDto(
            enabled=True,
            max_resolution=1,
            min_detection_score=1.1,
            min_recognition_score=1.1,
            model_name="modelName",
        ),
        urls=[
            "urls"
        ],
    ),
    map_=AdminConfigMapDto(
        dark_style="darkStyle",
        enabled=True,
        light_style="lightStyle",
    ),
    metadata=AdminConfigMetadataDto(
        faces=AdminConfigFacesDto(
            import_=True,
        ),
    ),
    new_version_check=AdminConfigNewVersionCheckDto(
        channel=ReleaseChannel.STABLE,
        enabled=True,
    ),
    nightly_tasks=AdminConfigNightlyTasksDto(
        cluster_new_faces=True,
        database_cleanup=True,
        generate_memories=True,
        missing_thumbnails=True,
        start_time="startTime",
        sync_quota_usage=True,
    ),
    notifications=AdminConfigNotificationsDto(
        smtp=AdminConfigSmtpDto(
            enabled=True,
            from_="from",
            reply_to="replyTo",
            transport=AdminConfigSmtpTransportDto(
                host="host",
                ignore_cert=True,
                password="password",
                port=1,
                secure=True,
                username="username",
            ),
        ),
    ),
    oauth=AdminConfigOAuthDto(
        allow_insecure_requests=True,
        auto_launch=True,
        auto_register=True,
        button_text="buttonText",
        client_id="clientId",
        client_secret="clientSecret",
        default_storage_quota=None,
        enabled=True,
        end_session_endpoint="endSessionEndpoint",
        issuer_url="issuerUrl",
        mobile_override_enabled=True,
        mobile_redirect_uri="mobileRedirectUri",
        profile_signing_algorithm="profileSigningAlgorithm",
        prompt="prompt",
        role_claim="roleClaim",
        scope="scope",
        signing_algorithm="signingAlgorithm",
        storage_label_claim="storageLabelClaim",
        storage_quota_claim="storageQuotaClaim",
        timeout=1,
        token_endpoint_auth_method=OAuthTokenEndpointAuthMethod.CLIENT_SECRET_POST,
    ),
    password_login=AdminConfigPasswordLoginDto(
        enabled=True,
    ),
    reverse_geocoding=AdminConfigReverseGeocodingDto(
        enabled=True,
    ),
    server=AdminConfigServerDto(
        external_domain="externalDomain",
        login_page_message="loginPageMessage",
        public_users=True,
    ),
    storage_template=AdminConfigStorageTemplateDto(
        enabled=True,
        hash_verification_enabled=True,
        template="template",
    ),
    templates=AdminConfigTemplatesDto(
        email=AdminConfigTemplateEmailsDto(
            album_invite_template="albumInviteTemplate",
            album_update_template="albumUpdateTemplate",
            welcome_template="welcomeTemplate",
        ),
    ),
    theme=AdminConfigThemeDto(
        custom_css="customCss",
    ),
    trash=AdminConfigTrashDto(
        days=1,
        enabled=True,
    ),
    user=AdminConfigUserDto(
        delete_delay=1,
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

**request:** `AdminConfigDto` 
    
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

<details><summary><code>client.system_config.<a href="src/fern/system_config/client.py#L508-L533">get_config_defaults</a>() -> AdminConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the default values for the system configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_config.get_config_defaults()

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

<details><summary><code>client.system_config.<a href="src/fern/system_config/client.py#L535-L562">get_storage_template_options</a>() -> SystemConfigTemplateStorageOptionDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve exemplary storage template options.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_config.get_storage_template_options()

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

## System metadata
<details><summary><code>client.system_metadata.<a href="src/fern/system_metadata/client.py#L31-L58">get_admin_onboarding</a>() -> AdminOnboardingUpdateDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current admin onboarding status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_metadata.get_admin_onboarding()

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

<details><summary><code>client.system_metadata.<a href="src/fern/system_metadata/client.py#L60-L91">update_admin_onboarding</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the admin onboarding status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_metadata.update_admin_onboarding(
    is_onboarded=True,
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

**request:** `AdminOnboardingUpdateDto` 
    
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

<details><summary><code>client.system_metadata.<a href="src/fern/system_metadata/client.py#L93-L120">get_reverse_geocoding_state</a>() -> ReverseGeocodingStateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current state of the reverse geocoding import.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_metadata.get_reverse_geocoding_state()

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

<details><summary><code>client.system_metadata.<a href="src/fern/system_metadata/client.py#L122-L149">get_version_check_state</a>() -> VersionCheckStateResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the current state of the version check process.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system_metadata.get_version_check_state()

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

## Tags
<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L31-L56">get_all_tags</a>() -> typing.List[TagResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of all tags.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.get_all_tags()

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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L58-L103">create_tag</a>(...) -> TagResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new tag by providing a name and optional color.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.create_tag(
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

**name:** `str` — Tag name
    
</dd>
</dl>

<dl>
<dd>

**color:** `typing.Optional[str]` — Tag color (hex)
    
</dd>
</dl>

<dl>
<dd>

**parent_id:** `typing.Optional[str]` — Parent tag ID
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L105-L137">upsert_tags</a>(...) -> typing.List[TagResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or update multiple tags in a single request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.upsert_tags(
    tags=[
        "tags"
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

**tags:** `typing.List[str]` — Tag names to upsert
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L139-L181">bulk_tag_assets</a>(...) -> TagBulkAssetsResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add multiple tags to multiple assets in a single request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.bulk_tag_assets(
    asset_ids=[
        "assetIds"
    ],
    tag_ids=[
        "tagIds"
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

**asset_ids:** `typing.List[str]` — Asset IDs
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.List[str]` — Tag IDs
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L183-L212">get_tag_by_id</a>(...) -> TagResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific tag by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.get_tag_by_id(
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L214-L256">update_tag</a>(...) -> TagResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing tag identified by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.update_tag(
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

**color:** `typing.Optional[str]` — Tag color (hex)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Tag name
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L258-L286">delete_tag</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific tag by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.delete_tag(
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L288-L323">tag_assets</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a tag to all the specified assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.tag_assets(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BulkIdsDto` 
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L325-L360">untag_assets</a>(...) -> typing.List[BulkIdResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a tag from all the specified assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.untag_assets(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BulkIdsDto` 
    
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

## Timeline
<details><summary><code>client.timeline.<a href="src/fern/timeline/client.py#L30-L142">get_time_bucket</a>(...) -> TimeBucketAssetResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a string of all asset ids in a given time bucket.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.timeline.get_time_bucket(
    bbox="11.075683,49.416711,11.117589,49.454875",
    time_bucket="2024-01-01T00:00:00.000Z",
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

**time_bucket:** `str` — Time bucket identifier in YYYY-MM-DDT00:00:00.000Z format
    
</dd>
</dl>

<dl>
<dd>

**album_id:** `typing.Optional[str]` — Filter assets belonging to a specific album
    
</dd>
</dl>

<dl>
<dd>

**bbox:** `typing.Optional[str]` — Bounding box coordinates as west,south,east,north (WGS84)
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status (true for favorites only, false for non-favorites only)
    
</dd>
</dl>

<dl>
<dd>

**is_trashed:** `typing.Optional[bool]` — Filter by trash status (true for trashed assets only, false for non-trashed only)
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[AssetOrder]` — Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[AssetOrderBy]` — Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)
    
</dd>
</dl>

<dl>
<dd>

**person_id:** `typing.Optional[str]` — Filter assets containing a specific person (face recognition)
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — Filter assets with a specific tag
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — Filter assets by specific user ID
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` — Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)
    
</dd>
</dl>

<dl>
<dd>

**with_coordinates:** `typing.Optional[bool]` — Include location data in the response
    
</dd>
</dl>

<dl>
<dd>

**with_partners:** `typing.Optional[bool]` — Include assets shared by partners
    
</dd>
</dl>

<dl>
<dd>

**with_stacked:** `typing.Optional[bool]` — Include stacked assets in the response. When true, only primary assets from stacks are returned.
    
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

<details><summary><code>client.timeline.<a href="src/fern/timeline/client.py#L144-L250">get_time_buckets</a>(...) -> typing.List[TimeBucketsResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of all minimal time buckets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.timeline.get_time_buckets(
    bbox="11.075683,49.416711,11.117589,49.454875",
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

**album_id:** `typing.Optional[str]` — Filter assets belonging to a specific album
    
</dd>
</dl>

<dl>
<dd>

**bbox:** `typing.Optional[str]` — Bounding box coordinates as west,south,east,north (WGS84)
    
</dd>
</dl>

<dl>
<dd>

**is_favorite:** `typing.Optional[bool]` — Filter by favorite status (true for favorites only, false for non-favorites only)
    
</dd>
</dl>

<dl>
<dd>

**is_trashed:** `typing.Optional[bool]` — Filter by trash status (true for trashed assets only, false for non-trashed only)
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[AssetOrder]` — Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[AssetOrderBy]` — Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)
    
</dd>
</dl>

<dl>
<dd>

**person_id:** `typing.Optional[str]` — Filter assets containing a specific person (face recognition)
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — Filter assets with a specific tag
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — Filter assets by specific user ID
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[AssetVisibility]` — Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)
    
</dd>
</dl>

<dl>
<dd>

**with_coordinates:** `typing.Optional[bool]` — Include location data in the response
    
</dd>
</dl>

<dl>
<dd>

**with_partners:** `typing.Optional[bool]` — Include assets shared by partners
    
</dd>
</dl>

<dl>
<dd>

**with_stacked:** `typing.Optional[bool]` — Include stacked assets in the response. When true, only primary assets from stacks are returned.
    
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

## Trash
<details><summary><code>client.trash.<a href="src/fern/trash/client.py#L29-L54">empty_trash</a>() -> TrashResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently delete all items in the trash.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trash.empty_trash()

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

<details><summary><code>client.trash.<a href="src/fern/trash/client.py#L56-L81">restore_trash</a>() -> TrashResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restore all items in the trash.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trash.restore_trash()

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

<details><summary><code>client.trash.<a href="src/fern/trash/client.py#L83-L115">restore_assets</a>(...) -> TrashResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restore specific assets from the trash.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.trash.restore_assets(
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

**request:** `BulkIdsDto` 
    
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

## Users
<details><summary><code>client.users.<a href="src/fern/users/client.py#L52-L77">search_users</a>() -> typing.List[UserResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of all users on the server.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.search_users()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L79-L104">get_my_user</a>() -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about the user making the API request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_my_user()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L106-L152">update_my_user</a>(...) -> UserAdminResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the current user making the API request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.update_my_user()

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

**avatar_color:** `typing.Optional[UserAvatarColor]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — User email
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — User name
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — User password (deprecated, use change password endpoint)
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L154-L205">get_my_calendar_heatmap</a>(...) -> CalendarHeatmapResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve activity counts for a specified period, in a calendar heatmap format.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_my_calendar_heatmap(
    from_=datetime.date.fromisoformat("2024-01-01"),
    to=datetime.date.fromisoformat("2024-01-01"),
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

**from:** `typing.Optional[datetime.date]` — Start date in UTC
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — End date in UTC
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[CalendarHeatmapType]` 
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L207-L232">get_user_license</a>() -> LicenseResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about whether the current user has a registered product key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_user_license()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L234-L272">set_user_license</a>(...) -> LicenseResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Register a product key for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.set_user_license(
    activation_key="activationKey",
    license_key="licenseKey",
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

**request:** `LicenseKeyDto` 
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L274-L298">delete_user_license</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the registered product key for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.delete_user_license()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L300-L325">get_user_onboarding</a>() -> OnboardingResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the onboarding status of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_user_onboarding()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L327-L359">set_user_onboarding</a>(...) -> OnboardingResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the onboarding status of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.set_user_onboarding(
    is_onboarded=True,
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

**is_onboarded:** `bool` — Is user onboarded
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L361-L385">delete_user_onboarding</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the onboarding status of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.delete_user_onboarding()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L387-L414">get_my_preferences</a>() -> UserPreferencesResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the preferences for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_my_preferences()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L416-L499">update_my_preferences</a>(...) -> UserPreferencesResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the preferences of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.update_my_preferences()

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

**request:** `UserPreferencesUpdateDto` 
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L501-L531">create_profile_image</a>(...) -> CreateProfileImageResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload and set a new profile image for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.create_profile_image(
    file="example_file",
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

**file:** `core.File` — Profile image file
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L533-L557">delete_profile_image</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the profile image of the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.delete_profile_image()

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L559-L588">get_user</a>(...) -> UserResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific user by their ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_user(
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L590-L609">get_profile_image</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the profile image file for a user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.users.get_profile_image(...)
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

## Views
<details><summary><code>client.views.<a href="src/fern/views/client.py#L26-L57">get_assets_by_original_path</a>(...) -> typing.List[AssetResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve assets that are children of a specific folder.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.views.get_assets_by_original_path(
    path="path",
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

**path:** `str` 
    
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

<details><summary><code>client.views.<a href="src/fern/views/client.py#L59-L84">get_unique_original_paths</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of unique folder paths from asset original paths.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.views.get_unique_original_paths()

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

## Workflows
<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L36-L97">search_workflows</a>(...) -> typing.List[WorkflowResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of workflows available to the authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.search_workflows()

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

**description:** `typing.Optional[str]` — Workflow description
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Workflow enabled
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Workflow ID
    
</dd>
</dl>

<dl>
<dd>

**logging:** `typing.Optional[bool]` — Workflow logs run results
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Workflow name
    
</dd>
</dl>

<dl>
<dd>

**trigger:** `typing.Optional[WorkflowTrigger]` — Workflow trigger type
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L99-L161">create_workflow</a>(...) -> WorkflowResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new workflow, the workflow can also be created with empty filters and actions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, WorkflowTrigger
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.create_workflow(
    trigger=WorkflowTrigger.ASSET_CREATE,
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

**trigger:** `WorkflowTrigger` — Workflow trigger type
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Workflow description
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Workflow enabled
    
</dd>
</dl>

<dl>
<dd>

**logging:** `typing.Optional[bool]` — Workflow logs run results
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Workflow name
    
</dd>
</dl>

<dl>
<dd>

**steps:** `typing.Optional[typing.List[WorkflowStepDto]]` 
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L163-L190">get_workflow_triggers</a>() -> typing.List[WorkflowTriggerResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of all available workflow triggers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.get_workflow_triggers()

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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L192-L221">get_workflow</a>(...) -> WorkflowResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve information about a specific workflow by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.get_workflow(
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L223-L289">update_workflow</a>(...) -> WorkflowResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the information of a specific workflow by its ID. This endpoint can be used to update the workflow name, description, trigger type, filters and actions order, etc.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.update_workflow(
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

**description:** `typing.Optional[str]` — Workflow description
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Workflow enabled
    
</dd>
</dl>

<dl>
<dd>

**logging:** `typing.Optional[bool]` — Workflow logs run results
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Workflow name
    
</dd>
</dl>

<dl>
<dd>

**steps:** `typing.Optional[typing.List[WorkflowStepDto]]` 
    
</dd>
</dl>

<dl>
<dd>

**trigger:** `typing.Optional[WorkflowTrigger]` — Workflow trigger type
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L291-L319">delete_workflow</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a workflow by its ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.delete_workflow(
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L321-L374">get_workflow_logs</a>(...) -> typing.List[WorkflowLogEntryDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve logs of a workflows runs by ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.get_workflow_logs(
    id="id",
    before=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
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

**before:** `typing.Optional[datetime.datetime]` — Filter by runs before a date/time
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of logs
    
</dd>
</dl>

<dl>
<dd>

**result:** `typing.Optional[WorkflowResult]` — Filter by run result
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L376-L407">get_workflow_for_share</a>(...) -> WorkflowShareResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a workflow details without ids, default values, etc.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflows.get_workflow_for_share(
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

