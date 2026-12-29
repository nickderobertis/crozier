



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .activity_response_dto import ActivityResponseDto
    from .activity_statistics_response_dto import ActivityStatisticsResponseDto
    from .admin_config_backups_dto import AdminConfigBackupsDto
    from .admin_config_clip_dto import AdminConfigClipDto
    from .admin_config_database_backup_dto import AdminConfigDatabaseBackupDto
    from .admin_config_dto import AdminConfigDto
    from .admin_config_duplicate_detection_dto import AdminConfigDuplicateDetectionDto
    from .admin_config_f_fmpeg_dto import AdminConfigFFmpegDto
    from .admin_config_f_fmpeg_realtime_dto import AdminConfigFFmpegRealtimeDto
    from .admin_config_faces_dto import AdminConfigFacesDto
    from .admin_config_facial_recognition_dto import AdminConfigFacialRecognitionDto
    from .admin_config_generated_fullsize_image_dto import AdminConfigGeneratedFullsizeImageDto
    from .admin_config_generated_image_dto import AdminConfigGeneratedImageDto
    from .admin_config_image_dto import AdminConfigImageDto
    from .admin_config_integrity_checks_dto import AdminConfigIntegrityChecksDto
    from .admin_config_integrity_checksum_job_dto import AdminConfigIntegrityChecksumJobDto
    from .admin_config_integrity_job_dto import AdminConfigIntegrityJobDto
    from .admin_config_job_dto import AdminConfigJobDto
    from .admin_config_job_settings_dto import AdminConfigJobSettingsDto
    from .admin_config_library_dto import AdminConfigLibraryDto
    from .admin_config_library_scan_dto import AdminConfigLibraryScanDto
    from .admin_config_library_watch_dto import AdminConfigLibraryWatchDto
    from .admin_config_logging_dto import AdminConfigLoggingDto
    from .admin_config_machine_learning_availability_checks_dto import AdminConfigMachineLearningAvailabilityChecksDto
    from .admin_config_machine_learning_dto import AdminConfigMachineLearningDto
    from .admin_config_map_dto import AdminConfigMapDto
    from .admin_config_metadata_dto import AdminConfigMetadataDto
    from .admin_config_new_version_check_dto import AdminConfigNewVersionCheckDto
    from .admin_config_nightly_tasks_dto import AdminConfigNightlyTasksDto
    from .admin_config_notifications_dto import AdminConfigNotificationsDto
    from .admin_config_o_auth_dto import AdminConfigOAuthDto
    from .admin_config_ocr_dto import AdminConfigOcrDto
    from .admin_config_password_login_dto import AdminConfigPasswordLoginDto
    from .admin_config_reverse_geocoding_dto import AdminConfigReverseGeocodingDto
    from .admin_config_server_dto import AdminConfigServerDto
    from .admin_config_smtp_dto import AdminConfigSmtpDto
    from .admin_config_smtp_transport_dto import AdminConfigSmtpTransportDto
    from .admin_config_storage_template_dto import AdminConfigStorageTemplateDto
    from .admin_config_template_emails_dto import AdminConfigTemplateEmailsDto
    from .admin_config_templates_dto import AdminConfigTemplatesDto
    from .admin_config_theme_dto import AdminConfigThemeDto
    from .admin_config_trash_dto import AdminConfigTrashDto
    from .admin_config_user_dto import AdminConfigUserDto
    from .admin_onboarding_update_dto import AdminOnboardingUpdateDto
    from .album_response_dto import AlbumResponseDto
    from .album_statistics_response_dto import AlbumStatisticsResponseDto
    from .album_user_add_dto import AlbumUserAddDto
    from .album_user_create_dto import AlbumUserCreateDto
    from .album_user_response_dto import AlbumUserResponseDto
    from .album_user_role import AlbumUserRole
    from .albums_add_assets_response_dto import AlbumsAddAssetsResponseDto
    from .albums_response import AlbumsResponse
    from .albums_update import AlbumsUpdate
    from .api_key_create_response_dto import ApiKeyCreateResponseDto
    from .api_key_response_dto import ApiKeyResponseDto
    from .asset_bulk_upload_check_item import AssetBulkUploadCheckItem
    from .asset_bulk_upload_check_response_dto import AssetBulkUploadCheckResponseDto
    from .asset_bulk_upload_check_result import AssetBulkUploadCheckResult
    from .asset_edit_action import AssetEditAction
    from .asset_edit_action_item_dto import AssetEditActionItemDto
    from .asset_edit_action_item_dto_parameters import AssetEditActionItemDtoParameters
    from .asset_edit_action_item_response_dto import AssetEditActionItemResponseDto
    from .asset_edit_action_item_response_dto_parameters import AssetEditActionItemResponseDtoParameters
    from .asset_edits_response_dto import AssetEditsResponseDto
    from .asset_face_response_dto import AssetFaceResponseDto
    from .asset_face_update_item import AssetFaceUpdateItem
    from .asset_file_response_dto import AssetFileResponseDto
    from .asset_file_type import AssetFileType
    from .asset_id_error_reason import AssetIdErrorReason
    from .asset_ids_dto import AssetIdsDto
    from .asset_ids_response_dto import AssetIdsResponseDto
    from .asset_job_name import AssetJobName
    from .asset_media_response_dto import AssetMediaResponseDto
    from .asset_media_size import AssetMediaSize
    from .asset_media_status import AssetMediaStatus
    from .asset_metadata_bulk_delete_item_dto import AssetMetadataBulkDeleteItemDto
    from .asset_metadata_bulk_response_dto import AssetMetadataBulkResponseDto
    from .asset_metadata_bulk_upsert_item_dto import AssetMetadataBulkUpsertItemDto
    from .asset_metadata_response_dto import AssetMetadataResponseDto
    from .asset_metadata_upsert_item_dto import AssetMetadataUpsertItemDto
    from .asset_ocr_response_dto import AssetOcrResponseDto
    from .asset_order import AssetOrder
    from .asset_order_by import AssetOrderBy
    from .asset_reject_reason import AssetRejectReason
    from .asset_response_dto import AssetResponseDto
    from .asset_stack_response_dto import AssetStackResponseDto
    from .asset_stats_response_dto import AssetStatsResponseDto
    from .asset_type_enum import AssetTypeEnum
    from .asset_upload_action import AssetUploadAction
    from .asset_visibility import AssetVisibility
    from .audio_codec import AudioCodec
    from .auth_status_response_dto import AuthStatusResponseDto
    from .avatar_update import AvatarUpdate
    from .bool_filter import BoolFilter
    from .bulk_id_error_reason import BulkIdErrorReason
    from .bulk_id_response_dto import BulkIdResponseDto
    from .bulk_ids_dto import BulkIdsDto
    from .calendar_heatmap_response_dto import CalendarHeatmapResponseDto
    from .calendar_heatmap_response_dto_series_item import CalendarHeatmapResponseDtoSeriesItem
    from .calendar_heatmap_type import CalendarHeatmapType
    from .cast_response import CastResponse
    from .cast_update import CastUpdate
    from .cluster_group_request_response_dto import ClusterGroupRequestResponseDto
    from .colorspace import Colorspace
    from .contributor_count_response_dto import ContributorCountResponseDto
    from .cq_mode import CqMode
    from .create_profile_image_response_dto import CreateProfileImageResponseDto
    from .crop_parameters import CropParameters
    from .database_backup_dto import DatabaseBackupDto
    from .database_backup_list_response_dto import DatabaseBackupListResponseDto
    from .date_filter import DateFilter
    from .date_filter_nullable import DateFilterNullable
    from .download_archive_info import DownloadArchiveInfo
    from .download_response import DownloadResponse
    from .download_response_dto import DownloadResponseDto
    from .download_update import DownloadUpdate
    from .duplicate_resolve_group_dto import DuplicateResolveGroupDto
    from .duplicate_response_dto import DuplicateResponseDto
    from .email_notifications_response import EmailNotificationsResponse
    from .email_notifications_update import EmailNotificationsUpdate
    from .enum_filter_asset_type import EnumFilterAssetType
    from .enum_filter_asset_visibility import EnumFilterAssetVisibility
    from .exif_response_dto import ExifResponseDto
    from .folders_response import FoldersResponse
    from .folders_update import FoldersUpdate
    from .hls_video_resolution import HlsVideoResolution
    from .id_filter import IdFilter
    from .id_filter_nullable import IdFilterNullable
    from .ids_filter import IdsFilter
    from .image_format import ImageFormat
    from .integrity_report import IntegrityReport
    from .integrity_report_response_dto import IntegrityReportResponseDto
    from .integrity_report_response_dto_items_item import IntegrityReportResponseDtoItemsItem
    from .integrity_report_summary_response_dto import IntegrityReportSummaryResponseDto
    from .job_name import JobName
    from .library_response_dto import LibraryResponseDto
    from .library_stats_response_dto import LibraryStatsResponseDto
    from .license_key_dto import LicenseKeyDto
    from .license_response_dto import LicenseResponseDto
    from .log_level import LogLevel
    from .login_response_dto import LoginResponseDto
    from .logout_response_dto import LogoutResponseDto
    from .maintenance_action import MaintenanceAction
    from .maintenance_auth_dto import MaintenanceAuthDto
    from .maintenance_detect_install_response_dto import MaintenanceDetectInstallResponseDto
    from .maintenance_detect_install_storage_folder_dto import MaintenanceDetectInstallStorageFolderDto
    from .maintenance_status_response_dto import MaintenanceStatusResponseDto
    from .manual_job_name import ManualJobName
    from .map_marker_response_dto import MapMarkerResponseDto
    from .map_reverse_geocode_response_dto import MapReverseGeocodeResponseDto
    from .memories_response import MemoriesResponse
    from .memories_update import MemoriesUpdate
    from .memory_data_dto import MemoryDataDto
    from .memory_response_dto import MemoryResponseDto
    from .memory_search_order import MemorySearchOrder
    from .memory_statistics_response_dto import MemoryStatisticsResponseDto
    from .memory_type import MemoryType
    from .merge_person_dto import MergePersonDto
    from .mirror_axis import MirrorAxis
    from .mirror_parameters import MirrorParameters
    from .notification_dto import NotificationDto
    from .notification_level import NotificationLevel
    from .notification_type import NotificationType
    from .number_filter import NumberFilter
    from .number_filter_nullable import NumberFilterNullable
    from .o_auth_authorize_response_dto import OAuthAuthorizeResponseDto
    from .o_auth_backchannel_logout_dto import OAuthBackchannelLogoutDto
    from .o_auth_callback_dto import OAuthCallbackDto
    from .o_auth_token_endpoint_auth_method import OAuthTokenEndpointAuthMethod
    from .onboarding_response_dto import OnboardingResponseDto
    from .partner_direction import PartnerDirection
    from .partner_response_dto import PartnerResponseDto
    from .people_response import PeopleResponse
    from .people_response_dto import PeopleResponseDto
    from .people_update import PeopleUpdate
    from .people_update_item import PeopleUpdateItem
    from .permission import Permission
    from .person_response_dto import PersonResponseDto
    from .person_statistics_response_dto import PersonStatisticsResponseDto
    from .places_response_dto import PlacesResponseDto
    from .plugin_method_response_dto import PluginMethodResponseDto
    from .plugin_method_response_dto_schema import PluginMethodResponseDtoSchema
    from .plugin_response_dto import PluginResponseDto
    from .plugin_template_response_dto import PluginTemplateResponseDto
    from .plugin_template_step_response_dto import PluginTemplateStepResponseDto
    from .public_config_dto import PublicConfigDto
    from .public_config_o_auth_dto import PublicConfigOAuthDto
    from .public_config_password_login_dto import PublicConfigPasswordLoginDto
    from .public_config_server_dto import PublicConfigServerDto
    from .public_config_theme_dto import PublicConfigThemeDto
    from .purchase_response import PurchaseResponse
    from .purchase_update import PurchaseUpdate
    from .queue_command import QueueCommand
    from .queue_job_response_dto import QueueJobResponseDto
    from .queue_job_status import QueueJobStatus
    from .queue_name import QueueName
    from .queue_response_dto import QueueResponseDto
    from .queue_response_legacy_dto import QueueResponseLegacyDto
    from .queue_statistics_dto import QueueStatisticsDto
    from .queue_status_legacy_dto import QueueStatusLegacyDto
    from .queues_response_legacy_dto import QueuesResponseLegacyDto
    from .ratings_response import RatingsResponse
    from .ratings_update import RatingsUpdate
    from .reaction_level import ReactionLevel
    from .reaction_type import ReactionType
    from .recently_added_response import RecentlyAddedResponse
    from .recently_added_update import RecentlyAddedUpdate
    from .release_channel import ReleaseChannel
    from .release_event_v1 import ReleaseEventV1
    from .release_type import ReleaseType
    from .reverse_geocoding_state_response_dto import ReverseGeocodingStateResponseDto
    from .rotate_parameters import RotateParameters
    from .search_album_response_dto import SearchAlbumResponseDto
    from .search_asset_response_dto import SearchAssetResponseDto
    from .search_explore_item import SearchExploreItem
    from .search_explore_response_dto import SearchExploreResponseDto
    from .search_facet_count_response_dto import SearchFacetCountResponseDto
    from .search_facet_response_dto import SearchFacetResponseDto
    from .search_filter import SearchFilter
    from .search_filter_branch import SearchFilterBranch
    from .search_order import SearchOrder
    from .search_order_field import SearchOrderField
    from .search_response_dto import SearchResponseDto
    from .search_statistics_response_dto import SearchStatisticsResponseDto
    from .search_suggestion_type import SearchSuggestionType
    from .server_about_response_dto import ServerAboutResponseDto
    from .server_apk_links_dto import ServerApkLinksDto
    from .server_config_dto import ServerConfigDto
    from .server_features_dto import ServerFeaturesDto
    from .server_media_types_response_dto import ServerMediaTypesResponseDto
    from .server_ping_response import ServerPingResponse
    from .server_stats_response_dto import ServerStatsResponseDto
    from .server_storage_response_dto import ServerStorageResponseDto
    from .server_version_history_response_dto import ServerVersionHistoryResponseDto
    from .server_version_response_dto import ServerVersionResponseDto
    from .session_create_response_dto import SessionCreateResponseDto
    from .session_response_dto import SessionResponseDto
    from .shared_link_response_dto import SharedLinkResponseDto
    from .shared_link_type import SharedLinkType
    from .shared_links_response import SharedLinksResponse
    from .shared_links_update import SharedLinksUpdate
    from .source_type import SourceType
    from .stack_response_dto import StackResponseDto
    from .storage_folder import StorageFolder
    from .string_filter import StringFilter
    from .string_filter_nullable import StringFilterNullable
    from .string_pattern_filter import StringPatternFilter
    from .string_similarity_filter import StringSimilarityFilter
    from .sync_ack_dto import SyncAckDto
    from .sync_ack_v1 import SyncAckV1
    from .sync_album_delete_v1 import SyncAlbumDeleteV1
    from .sync_album_to_asset_delete_v1 import SyncAlbumToAssetDeleteV1
    from .sync_album_to_asset_v1 import SyncAlbumToAssetV1
    from .sync_album_user_delete_v1 import SyncAlbumUserDeleteV1
    from .sync_album_user_v1 import SyncAlbumUserV1
    from .sync_album_v1 import SyncAlbumV1
    from .sync_album_v2 import SyncAlbumV2
    from .sync_asset_delete_v1 import SyncAssetDeleteV1
    from .sync_asset_edit_delete_v1 import SyncAssetEditDeleteV1
    from .sync_asset_edit_v1 import SyncAssetEditV1
    from .sync_asset_exif_v1 import SyncAssetExifV1
    from .sync_asset_face_delete_v1 import SyncAssetFaceDeleteV1
    from .sync_asset_face_v1 import SyncAssetFaceV1
    from .sync_asset_face_v3 import SyncAssetFaceV3
    from .sync_asset_metadata_delete_v1 import SyncAssetMetadataDeleteV1
    from .sync_asset_metadata_v1 import SyncAssetMetadataV1
    from .sync_asset_ocr_delete_v1 import SyncAssetOcrDeleteV1
    from .sync_asset_ocr_v1 import SyncAssetOcrV1
    from .sync_asset_v1 import SyncAssetV1
    from .sync_asset_v2 import SyncAssetV2
    from .sync_auth_user_v1 import SyncAuthUserV1
    from .sync_auth_user_v2 import SyncAuthUserV2
    from .sync_complete_v1 import SyncCompleteV1
    from .sync_entity_type import SyncEntityType
    from .sync_memory_asset_delete_v1 import SyncMemoryAssetDeleteV1
    from .sync_memory_asset_v1 import SyncMemoryAssetV1
    from .sync_memory_delete_v1 import SyncMemoryDeleteV1
    from .sync_memory_v1 import SyncMemoryV1
    from .sync_partner_delete_v1 import SyncPartnerDeleteV1
    from .sync_partner_v1 import SyncPartnerV1
    from .sync_person_delete_v1 import SyncPersonDeleteV1
    from .sync_person_v1 import SyncPersonV1
    from .sync_request_type import SyncRequestType
    from .sync_reset_v1 import SyncResetV1
    from .sync_stack_delete_v1 import SyncStackDeleteV1
    from .sync_stack_v1 import SyncStackV1
    from .sync_user_delete_v1 import SyncUserDeleteV1
    from .sync_user_metadata_delete_v1 import SyncUserMetadataDeleteV1
    from .sync_user_metadata_v1 import SyncUserMetadataV1
    from .sync_user_v1 import SyncUserV1
    from .system_config_template_storage_option_dto import SystemConfigTemplateStorageOptionDto
    from .tag_bulk_assets_response_dto import TagBulkAssetsResponseDto
    from .tag_response_dto import TagResponseDto
    from .tags_response import TagsResponse
    from .tags_update import TagsUpdate
    from .template_response_dto import TemplateResponseDto
    from .test_email_response_dto import TestEmailResponseDto
    from .time_bucket_asset_response_dto import TimeBucketAssetResponseDto
    from .time_buckets_response_dto import TimeBucketsResponseDto
    from .tone_mapping import ToneMapping
    from .transcode_hw_accel import TranscodeHwAccel
    from .transcode_policy import TranscodePolicy
    from .trash_response_dto import TrashResponseDto
    from .usage_by_user_dto import UsageByUserDto
    from .user_admin_response_dto import UserAdminResponseDto
    from .user_avatar_color import UserAvatarColor
    from .user_config_clip_dto import UserConfigClipDto
    from .user_config_dto import UserConfigDto
    from .user_config_duplicate_detection_dto import UserConfigDuplicateDetectionDto
    from .user_config_f_fmpeg_dto import UserConfigFFmpegDto
    from .user_config_f_fmpeg_realtime_dto import UserConfigFFmpegRealtimeDto
    from .user_config_facial_recognition_dto import UserConfigFacialRecognitionDto
    from .user_config_generated_fullsize_image_dto import UserConfigGeneratedFullsizeImageDto
    from .user_config_generated_image_dto import UserConfigGeneratedImageDto
    from .user_config_image_dto import UserConfigImageDto
    from .user_config_machine_learning_dto import UserConfigMachineLearningDto
    from .user_config_map_dto import UserConfigMapDto
    from .user_config_o_auth_dto import UserConfigOAuthDto
    from .user_config_ocr_dto import UserConfigOcrDto
    from .user_config_password_login_dto import UserConfigPasswordLoginDto
    from .user_config_reverse_geocoding_dto import UserConfigReverseGeocodingDto
    from .user_config_server_dto import UserConfigServerDto
    from .user_config_theme_dto import UserConfigThemeDto
    from .user_config_trash_dto import UserConfigTrashDto
    from .user_config_user_dto import UserConfigUserDto
    from .user_license import UserLicense
    from .user_metadata_key import UserMetadataKey
    from .user_preferences_response_dto import UserPreferencesResponseDto
    from .user_preferences_update_dto import UserPreferencesUpdateDto
    from .user_response_dto import UserResponseDto
    from .user_status import UserStatus
    from .validate_access_token_response_dto import ValidateAccessTokenResponseDto
    from .validate_library_import_path_response_dto import ValidateLibraryImportPathResponseDto
    from .validate_library_response_dto import ValidateLibraryResponseDto
    from .version_check_state_response_dto import VersionCheckStateResponseDto
    from .video_codec import VideoCodec
    from .video_container import VideoContainer
    from .workflow_log_entry_dto import WorkflowLogEntryDto
    from .workflow_log_entry_dto_last_step import WorkflowLogEntryDtoLastStep
    from .workflow_response_dto import WorkflowResponseDto
    from .workflow_result import WorkflowResult
    from .workflow_share_response_dto import WorkflowShareResponseDto
    from .workflow_share_step_dto import WorkflowShareStepDto
    from .workflow_step_dto import WorkflowStepDto
    from .workflow_trigger import WorkflowTrigger
    from .workflow_trigger_response_dto import WorkflowTriggerResponseDto
    from .workflow_type import WorkflowType
_dynamic_imports: typing.Dict[str, str] = {
    "ActivityResponseDto": ".activity_response_dto",
    "ActivityStatisticsResponseDto": ".activity_statistics_response_dto",
    "AdminConfigBackupsDto": ".admin_config_backups_dto",
    "AdminConfigClipDto": ".admin_config_clip_dto",
    "AdminConfigDatabaseBackupDto": ".admin_config_database_backup_dto",
    "AdminConfigDto": ".admin_config_dto",
    "AdminConfigDuplicateDetectionDto": ".admin_config_duplicate_detection_dto",
    "AdminConfigFFmpegDto": ".admin_config_f_fmpeg_dto",
    "AdminConfigFFmpegRealtimeDto": ".admin_config_f_fmpeg_realtime_dto",
    "AdminConfigFacesDto": ".admin_config_faces_dto",
    "AdminConfigFacialRecognitionDto": ".admin_config_facial_recognition_dto",
    "AdminConfigGeneratedFullsizeImageDto": ".admin_config_generated_fullsize_image_dto",
    "AdminConfigGeneratedImageDto": ".admin_config_generated_image_dto",
    "AdminConfigImageDto": ".admin_config_image_dto",
    "AdminConfigIntegrityChecksDto": ".admin_config_integrity_checks_dto",
    "AdminConfigIntegrityChecksumJobDto": ".admin_config_integrity_checksum_job_dto",
    "AdminConfigIntegrityJobDto": ".admin_config_integrity_job_dto",
    "AdminConfigJobDto": ".admin_config_job_dto",
    "AdminConfigJobSettingsDto": ".admin_config_job_settings_dto",
    "AdminConfigLibraryDto": ".admin_config_library_dto",
    "AdminConfigLibraryScanDto": ".admin_config_library_scan_dto",
    "AdminConfigLibraryWatchDto": ".admin_config_library_watch_dto",
    "AdminConfigLoggingDto": ".admin_config_logging_dto",
    "AdminConfigMachineLearningAvailabilityChecksDto": ".admin_config_machine_learning_availability_checks_dto",
    "AdminConfigMachineLearningDto": ".admin_config_machine_learning_dto",
    "AdminConfigMapDto": ".admin_config_map_dto",
    "AdminConfigMetadataDto": ".admin_config_metadata_dto",
    "AdminConfigNewVersionCheckDto": ".admin_config_new_version_check_dto",
    "AdminConfigNightlyTasksDto": ".admin_config_nightly_tasks_dto",
    "AdminConfigNotificationsDto": ".admin_config_notifications_dto",
    "AdminConfigOAuthDto": ".admin_config_o_auth_dto",
    "AdminConfigOcrDto": ".admin_config_ocr_dto",
    "AdminConfigPasswordLoginDto": ".admin_config_password_login_dto",
    "AdminConfigReverseGeocodingDto": ".admin_config_reverse_geocoding_dto",
    "AdminConfigServerDto": ".admin_config_server_dto",
    "AdminConfigSmtpDto": ".admin_config_smtp_dto",
    "AdminConfigSmtpTransportDto": ".admin_config_smtp_transport_dto",
    "AdminConfigStorageTemplateDto": ".admin_config_storage_template_dto",
    "AdminConfigTemplateEmailsDto": ".admin_config_template_emails_dto",
    "AdminConfigTemplatesDto": ".admin_config_templates_dto",
    "AdminConfigThemeDto": ".admin_config_theme_dto",
    "AdminConfigTrashDto": ".admin_config_trash_dto",
    "AdminConfigUserDto": ".admin_config_user_dto",
    "AdminOnboardingUpdateDto": ".admin_onboarding_update_dto",
    "AlbumResponseDto": ".album_response_dto",
    "AlbumStatisticsResponseDto": ".album_statistics_response_dto",
    "AlbumUserAddDto": ".album_user_add_dto",
    "AlbumUserCreateDto": ".album_user_create_dto",
    "AlbumUserResponseDto": ".album_user_response_dto",
    "AlbumUserRole": ".album_user_role",
    "AlbumsAddAssetsResponseDto": ".albums_add_assets_response_dto",
    "AlbumsResponse": ".albums_response",
    "AlbumsUpdate": ".albums_update",
    "ApiKeyCreateResponseDto": ".api_key_create_response_dto",
    "ApiKeyResponseDto": ".api_key_response_dto",
    "AssetBulkUploadCheckItem": ".asset_bulk_upload_check_item",
    "AssetBulkUploadCheckResponseDto": ".asset_bulk_upload_check_response_dto",
    "AssetBulkUploadCheckResult": ".asset_bulk_upload_check_result",
    "AssetEditAction": ".asset_edit_action",
    "AssetEditActionItemDto": ".asset_edit_action_item_dto",
    "AssetEditActionItemDtoParameters": ".asset_edit_action_item_dto_parameters",
    "AssetEditActionItemResponseDto": ".asset_edit_action_item_response_dto",
    "AssetEditActionItemResponseDtoParameters": ".asset_edit_action_item_response_dto_parameters",
    "AssetEditsResponseDto": ".asset_edits_response_dto",
    "AssetFaceResponseDto": ".asset_face_response_dto",
    "AssetFaceUpdateItem": ".asset_face_update_item",
    "AssetFileResponseDto": ".asset_file_response_dto",
    "AssetFileType": ".asset_file_type",
    "AssetIdErrorReason": ".asset_id_error_reason",
    "AssetIdsDto": ".asset_ids_dto",
    "AssetIdsResponseDto": ".asset_ids_response_dto",
    "AssetJobName": ".asset_job_name",
    "AssetMediaResponseDto": ".asset_media_response_dto",
    "AssetMediaSize": ".asset_media_size",
    "AssetMediaStatus": ".asset_media_status",
    "AssetMetadataBulkDeleteItemDto": ".asset_metadata_bulk_delete_item_dto",
    "AssetMetadataBulkResponseDto": ".asset_metadata_bulk_response_dto",
    "AssetMetadataBulkUpsertItemDto": ".asset_metadata_bulk_upsert_item_dto",
    "AssetMetadataResponseDto": ".asset_metadata_response_dto",
    "AssetMetadataUpsertItemDto": ".asset_metadata_upsert_item_dto",
    "AssetOcrResponseDto": ".asset_ocr_response_dto",
    "AssetOrder": ".asset_order",
    "AssetOrderBy": ".asset_order_by",
    "AssetRejectReason": ".asset_reject_reason",
    "AssetResponseDto": ".asset_response_dto",
    "AssetStackResponseDto": ".asset_stack_response_dto",
    "AssetStatsResponseDto": ".asset_stats_response_dto",
    "AssetTypeEnum": ".asset_type_enum",
    "AssetUploadAction": ".asset_upload_action",
    "AssetVisibility": ".asset_visibility",
    "AudioCodec": ".audio_codec",
    "AuthStatusResponseDto": ".auth_status_response_dto",
    "AvatarUpdate": ".avatar_update",
    "BoolFilter": ".bool_filter",
    "BulkIdErrorReason": ".bulk_id_error_reason",
    "BulkIdResponseDto": ".bulk_id_response_dto",
    "BulkIdsDto": ".bulk_ids_dto",
    "CalendarHeatmapResponseDto": ".calendar_heatmap_response_dto",
    "CalendarHeatmapResponseDtoSeriesItem": ".calendar_heatmap_response_dto_series_item",
    "CalendarHeatmapType": ".calendar_heatmap_type",
    "CastResponse": ".cast_response",
    "CastUpdate": ".cast_update",
    "ClusterGroupRequestResponseDto": ".cluster_group_request_response_dto",
    "Colorspace": ".colorspace",
    "ContributorCountResponseDto": ".contributor_count_response_dto",
    "CqMode": ".cq_mode",
    "CreateProfileImageResponseDto": ".create_profile_image_response_dto",
    "CropParameters": ".crop_parameters",
    "DatabaseBackupDto": ".database_backup_dto",
    "DatabaseBackupListResponseDto": ".database_backup_list_response_dto",
    "DateFilter": ".date_filter",
    "DateFilterNullable": ".date_filter_nullable",
    "DownloadArchiveInfo": ".download_archive_info",
    "DownloadResponse": ".download_response",
    "DownloadResponseDto": ".download_response_dto",
    "DownloadUpdate": ".download_update",
    "DuplicateResolveGroupDto": ".duplicate_resolve_group_dto",
    "DuplicateResponseDto": ".duplicate_response_dto",
    "EmailNotificationsResponse": ".email_notifications_response",
    "EmailNotificationsUpdate": ".email_notifications_update",
    "EnumFilterAssetType": ".enum_filter_asset_type",
    "EnumFilterAssetVisibility": ".enum_filter_asset_visibility",
    "ExifResponseDto": ".exif_response_dto",
    "FoldersResponse": ".folders_response",
    "FoldersUpdate": ".folders_update",
    "HlsVideoResolution": ".hls_video_resolution",
    "IdFilter": ".id_filter",
    "IdFilterNullable": ".id_filter_nullable",
    "IdsFilter": ".ids_filter",
    "ImageFormat": ".image_format",
    "IntegrityReport": ".integrity_report",
    "IntegrityReportResponseDto": ".integrity_report_response_dto",
    "IntegrityReportResponseDtoItemsItem": ".integrity_report_response_dto_items_item",
    "IntegrityReportSummaryResponseDto": ".integrity_report_summary_response_dto",
    "JobName": ".job_name",
    "LibraryResponseDto": ".library_response_dto",
    "LibraryStatsResponseDto": ".library_stats_response_dto",
    "LicenseKeyDto": ".license_key_dto",
    "LicenseResponseDto": ".license_response_dto",
    "LogLevel": ".log_level",
    "LoginResponseDto": ".login_response_dto",
    "LogoutResponseDto": ".logout_response_dto",
    "MaintenanceAction": ".maintenance_action",
    "MaintenanceAuthDto": ".maintenance_auth_dto",
    "MaintenanceDetectInstallResponseDto": ".maintenance_detect_install_response_dto",
    "MaintenanceDetectInstallStorageFolderDto": ".maintenance_detect_install_storage_folder_dto",
    "MaintenanceStatusResponseDto": ".maintenance_status_response_dto",
    "ManualJobName": ".manual_job_name",
    "MapMarkerResponseDto": ".map_marker_response_dto",
    "MapReverseGeocodeResponseDto": ".map_reverse_geocode_response_dto",
    "MemoriesResponse": ".memories_response",
    "MemoriesUpdate": ".memories_update",
    "MemoryDataDto": ".memory_data_dto",
    "MemoryResponseDto": ".memory_response_dto",
    "MemorySearchOrder": ".memory_search_order",
    "MemoryStatisticsResponseDto": ".memory_statistics_response_dto",
    "MemoryType": ".memory_type",
    "MergePersonDto": ".merge_person_dto",
    "MirrorAxis": ".mirror_axis",
    "MirrorParameters": ".mirror_parameters",
    "NotificationDto": ".notification_dto",
    "NotificationLevel": ".notification_level",
    "NotificationType": ".notification_type",
    "NumberFilter": ".number_filter",
    "NumberFilterNullable": ".number_filter_nullable",
    "OAuthAuthorizeResponseDto": ".o_auth_authorize_response_dto",
    "OAuthBackchannelLogoutDto": ".o_auth_backchannel_logout_dto",
    "OAuthCallbackDto": ".o_auth_callback_dto",
    "OAuthTokenEndpointAuthMethod": ".o_auth_token_endpoint_auth_method",
    "OnboardingResponseDto": ".onboarding_response_dto",
    "PartnerDirection": ".partner_direction",
    "PartnerResponseDto": ".partner_response_dto",
    "PeopleResponse": ".people_response",
    "PeopleResponseDto": ".people_response_dto",
    "PeopleUpdate": ".people_update",
    "PeopleUpdateItem": ".people_update_item",
    "Permission": ".permission",
    "PersonResponseDto": ".person_response_dto",
    "PersonStatisticsResponseDto": ".person_statistics_response_dto",
    "PlacesResponseDto": ".places_response_dto",
    "PluginMethodResponseDto": ".plugin_method_response_dto",
    "PluginMethodResponseDtoSchema": ".plugin_method_response_dto_schema",
    "PluginResponseDto": ".plugin_response_dto",
    "PluginTemplateResponseDto": ".plugin_template_response_dto",
    "PluginTemplateStepResponseDto": ".plugin_template_step_response_dto",
    "PublicConfigDto": ".public_config_dto",
    "PublicConfigOAuthDto": ".public_config_o_auth_dto",
    "PublicConfigPasswordLoginDto": ".public_config_password_login_dto",
    "PublicConfigServerDto": ".public_config_server_dto",
    "PublicConfigThemeDto": ".public_config_theme_dto",
    "PurchaseResponse": ".purchase_response",
    "PurchaseUpdate": ".purchase_update",
    "QueueCommand": ".queue_command",
    "QueueJobResponseDto": ".queue_job_response_dto",
    "QueueJobStatus": ".queue_job_status",
    "QueueName": ".queue_name",
    "QueueResponseDto": ".queue_response_dto",
    "QueueResponseLegacyDto": ".queue_response_legacy_dto",
    "QueueStatisticsDto": ".queue_statistics_dto",
    "QueueStatusLegacyDto": ".queue_status_legacy_dto",
    "QueuesResponseLegacyDto": ".queues_response_legacy_dto",
    "RatingsResponse": ".ratings_response",
    "RatingsUpdate": ".ratings_update",
    "ReactionLevel": ".reaction_level",
    "ReactionType": ".reaction_type",
    "RecentlyAddedResponse": ".recently_added_response",
    "RecentlyAddedUpdate": ".recently_added_update",
    "ReleaseChannel": ".release_channel",
    "ReleaseEventV1": ".release_event_v1",
    "ReleaseType": ".release_type",
    "ReverseGeocodingStateResponseDto": ".reverse_geocoding_state_response_dto",
    "RotateParameters": ".rotate_parameters",
    "SearchAlbumResponseDto": ".search_album_response_dto",
    "SearchAssetResponseDto": ".search_asset_response_dto",
    "SearchExploreItem": ".search_explore_item",
    "SearchExploreResponseDto": ".search_explore_response_dto",
    "SearchFacetCountResponseDto": ".search_facet_count_response_dto",
    "SearchFacetResponseDto": ".search_facet_response_dto",
    "SearchFilter": ".search_filter",
    "SearchFilterBranch": ".search_filter_branch",
    "SearchOrder": ".search_order",
    "SearchOrderField": ".search_order_field",
    "SearchResponseDto": ".search_response_dto",
    "SearchStatisticsResponseDto": ".search_statistics_response_dto",
    "SearchSuggestionType": ".search_suggestion_type",
    "ServerAboutResponseDto": ".server_about_response_dto",
    "ServerApkLinksDto": ".server_apk_links_dto",
    "ServerConfigDto": ".server_config_dto",
    "ServerFeaturesDto": ".server_features_dto",
    "ServerMediaTypesResponseDto": ".server_media_types_response_dto",
    "ServerPingResponse": ".server_ping_response",
    "ServerStatsResponseDto": ".server_stats_response_dto",
    "ServerStorageResponseDto": ".server_storage_response_dto",
    "ServerVersionHistoryResponseDto": ".server_version_history_response_dto",
    "ServerVersionResponseDto": ".server_version_response_dto",
    "SessionCreateResponseDto": ".session_create_response_dto",
    "SessionResponseDto": ".session_response_dto",
    "SharedLinkResponseDto": ".shared_link_response_dto",
    "SharedLinkType": ".shared_link_type",
    "SharedLinksResponse": ".shared_links_response",
    "SharedLinksUpdate": ".shared_links_update",
    "SourceType": ".source_type",
    "StackResponseDto": ".stack_response_dto",
    "StorageFolder": ".storage_folder",
    "StringFilter": ".string_filter",
    "StringFilterNullable": ".string_filter_nullable",
    "StringPatternFilter": ".string_pattern_filter",
    "StringSimilarityFilter": ".string_similarity_filter",
    "SyncAckDto": ".sync_ack_dto",
    "SyncAckV1": ".sync_ack_v1",
    "SyncAlbumDeleteV1": ".sync_album_delete_v1",
    "SyncAlbumToAssetDeleteV1": ".sync_album_to_asset_delete_v1",
    "SyncAlbumToAssetV1": ".sync_album_to_asset_v1",
    "SyncAlbumUserDeleteV1": ".sync_album_user_delete_v1",
    "SyncAlbumUserV1": ".sync_album_user_v1",
    "SyncAlbumV1": ".sync_album_v1",
    "SyncAlbumV2": ".sync_album_v2",
    "SyncAssetDeleteV1": ".sync_asset_delete_v1",
    "SyncAssetEditDeleteV1": ".sync_asset_edit_delete_v1",
    "SyncAssetEditV1": ".sync_asset_edit_v1",
    "SyncAssetExifV1": ".sync_asset_exif_v1",
    "SyncAssetFaceDeleteV1": ".sync_asset_face_delete_v1",
    "SyncAssetFaceV1": ".sync_asset_face_v1",
    "SyncAssetFaceV3": ".sync_asset_face_v3",
    "SyncAssetMetadataDeleteV1": ".sync_asset_metadata_delete_v1",
    "SyncAssetMetadataV1": ".sync_asset_metadata_v1",
    "SyncAssetOcrDeleteV1": ".sync_asset_ocr_delete_v1",
    "SyncAssetOcrV1": ".sync_asset_ocr_v1",
    "SyncAssetV1": ".sync_asset_v1",
    "SyncAssetV2": ".sync_asset_v2",
    "SyncAuthUserV1": ".sync_auth_user_v1",
    "SyncAuthUserV2": ".sync_auth_user_v2",
    "SyncCompleteV1": ".sync_complete_v1",
    "SyncEntityType": ".sync_entity_type",
    "SyncMemoryAssetDeleteV1": ".sync_memory_asset_delete_v1",
    "SyncMemoryAssetV1": ".sync_memory_asset_v1",
    "SyncMemoryDeleteV1": ".sync_memory_delete_v1",
    "SyncMemoryV1": ".sync_memory_v1",
    "SyncPartnerDeleteV1": ".sync_partner_delete_v1",
    "SyncPartnerV1": ".sync_partner_v1",
    "SyncPersonDeleteV1": ".sync_person_delete_v1",
    "SyncPersonV1": ".sync_person_v1",
    "SyncRequestType": ".sync_request_type",
    "SyncResetV1": ".sync_reset_v1",
    "SyncStackDeleteV1": ".sync_stack_delete_v1",
    "SyncStackV1": ".sync_stack_v1",
    "SyncUserDeleteV1": ".sync_user_delete_v1",
    "SyncUserMetadataDeleteV1": ".sync_user_metadata_delete_v1",
    "SyncUserMetadataV1": ".sync_user_metadata_v1",
    "SyncUserV1": ".sync_user_v1",
    "SystemConfigTemplateStorageOptionDto": ".system_config_template_storage_option_dto",
    "TagBulkAssetsResponseDto": ".tag_bulk_assets_response_dto",
    "TagResponseDto": ".tag_response_dto",
    "TagsResponse": ".tags_response",
    "TagsUpdate": ".tags_update",
    "TemplateResponseDto": ".template_response_dto",
    "TestEmailResponseDto": ".test_email_response_dto",
    "TimeBucketAssetResponseDto": ".time_bucket_asset_response_dto",
    "TimeBucketsResponseDto": ".time_buckets_response_dto",
    "ToneMapping": ".tone_mapping",
    "TranscodeHwAccel": ".transcode_hw_accel",
    "TranscodePolicy": ".transcode_policy",
    "TrashResponseDto": ".trash_response_dto",
    "UsageByUserDto": ".usage_by_user_dto",
    "UserAdminResponseDto": ".user_admin_response_dto",
    "UserAvatarColor": ".user_avatar_color",
    "UserConfigClipDto": ".user_config_clip_dto",
    "UserConfigDto": ".user_config_dto",
    "UserConfigDuplicateDetectionDto": ".user_config_duplicate_detection_dto",
    "UserConfigFFmpegDto": ".user_config_f_fmpeg_dto",
    "UserConfigFFmpegRealtimeDto": ".user_config_f_fmpeg_realtime_dto",
    "UserConfigFacialRecognitionDto": ".user_config_facial_recognition_dto",
    "UserConfigGeneratedFullsizeImageDto": ".user_config_generated_fullsize_image_dto",
    "UserConfigGeneratedImageDto": ".user_config_generated_image_dto",
    "UserConfigImageDto": ".user_config_image_dto",
    "UserConfigMachineLearningDto": ".user_config_machine_learning_dto",
    "UserConfigMapDto": ".user_config_map_dto",
    "UserConfigOAuthDto": ".user_config_o_auth_dto",
    "UserConfigOcrDto": ".user_config_ocr_dto",
    "UserConfigPasswordLoginDto": ".user_config_password_login_dto",
    "UserConfigReverseGeocodingDto": ".user_config_reverse_geocoding_dto",
    "UserConfigServerDto": ".user_config_server_dto",
    "UserConfigThemeDto": ".user_config_theme_dto",
    "UserConfigTrashDto": ".user_config_trash_dto",
    "UserConfigUserDto": ".user_config_user_dto",
    "UserLicense": ".user_license",
    "UserMetadataKey": ".user_metadata_key",
    "UserPreferencesResponseDto": ".user_preferences_response_dto",
    "UserPreferencesUpdateDto": ".user_preferences_update_dto",
    "UserResponseDto": ".user_response_dto",
    "UserStatus": ".user_status",
    "ValidateAccessTokenResponseDto": ".validate_access_token_response_dto",
    "ValidateLibraryImportPathResponseDto": ".validate_library_import_path_response_dto",
    "ValidateLibraryResponseDto": ".validate_library_response_dto",
    "VersionCheckStateResponseDto": ".version_check_state_response_dto",
    "VideoCodec": ".video_codec",
    "VideoContainer": ".video_container",
    "WorkflowLogEntryDto": ".workflow_log_entry_dto",
    "WorkflowLogEntryDtoLastStep": ".workflow_log_entry_dto_last_step",
    "WorkflowResponseDto": ".workflow_response_dto",
    "WorkflowResult": ".workflow_result",
    "WorkflowShareResponseDto": ".workflow_share_response_dto",
    "WorkflowShareStepDto": ".workflow_share_step_dto",
    "WorkflowStepDto": ".workflow_step_dto",
    "WorkflowTrigger": ".workflow_trigger",
    "WorkflowTriggerResponseDto": ".workflow_trigger_response_dto",
    "WorkflowType": ".workflow_type",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ActivityResponseDto",
    "ActivityStatisticsResponseDto",
    "AdminConfigBackupsDto",
    "AdminConfigClipDto",
    "AdminConfigDatabaseBackupDto",
    "AdminConfigDto",
    "AdminConfigDuplicateDetectionDto",
    "AdminConfigFFmpegDto",
    "AdminConfigFFmpegRealtimeDto",
    "AdminConfigFacesDto",
    "AdminConfigFacialRecognitionDto",
    "AdminConfigGeneratedFullsizeImageDto",
    "AdminConfigGeneratedImageDto",
    "AdminConfigImageDto",
    "AdminConfigIntegrityChecksDto",
    "AdminConfigIntegrityChecksumJobDto",
    "AdminConfigIntegrityJobDto",
    "AdminConfigJobDto",
    "AdminConfigJobSettingsDto",
    "AdminConfigLibraryDto",
    "AdminConfigLibraryScanDto",
    "AdminConfigLibraryWatchDto",
    "AdminConfigLoggingDto",
    "AdminConfigMachineLearningAvailabilityChecksDto",
    "AdminConfigMachineLearningDto",
    "AdminConfigMapDto",
    "AdminConfigMetadataDto",
    "AdminConfigNewVersionCheckDto",
    "AdminConfigNightlyTasksDto",
    "AdminConfigNotificationsDto",
    "AdminConfigOAuthDto",
    "AdminConfigOcrDto",
    "AdminConfigPasswordLoginDto",
    "AdminConfigReverseGeocodingDto",
    "AdminConfigServerDto",
    "AdminConfigSmtpDto",
    "AdminConfigSmtpTransportDto",
    "AdminConfigStorageTemplateDto",
    "AdminConfigTemplateEmailsDto",
    "AdminConfigTemplatesDto",
    "AdminConfigThemeDto",
    "AdminConfigTrashDto",
    "AdminConfigUserDto",
    "AdminOnboardingUpdateDto",
    "AlbumResponseDto",
    "AlbumStatisticsResponseDto",
    "AlbumUserAddDto",
    "AlbumUserCreateDto",
    "AlbumUserResponseDto",
    "AlbumUserRole",
    "AlbumsAddAssetsResponseDto",
    "AlbumsResponse",
    "AlbumsUpdate",
    "ApiKeyCreateResponseDto",
    "ApiKeyResponseDto",
    "AssetBulkUploadCheckItem",
    "AssetBulkUploadCheckResponseDto",
    "AssetBulkUploadCheckResult",
    "AssetEditAction",
    "AssetEditActionItemDto",
    "AssetEditActionItemDtoParameters",
    "AssetEditActionItemResponseDto",
    "AssetEditActionItemResponseDtoParameters",
    "AssetEditsResponseDto",
    "AssetFaceResponseDto",
    "AssetFaceUpdateItem",
    "AssetFileResponseDto",
    "AssetFileType",
    "AssetIdErrorReason",
    "AssetIdsDto",
    "AssetIdsResponseDto",
    "AssetJobName",
    "AssetMediaResponseDto",
    "AssetMediaSize",
    "AssetMediaStatus",
    "AssetMetadataBulkDeleteItemDto",
    "AssetMetadataBulkResponseDto",
    "AssetMetadataBulkUpsertItemDto",
    "AssetMetadataResponseDto",
    "AssetMetadataUpsertItemDto",
    "AssetOcrResponseDto",
    "AssetOrder",
    "AssetOrderBy",
    "AssetRejectReason",
    "AssetResponseDto",
    "AssetStackResponseDto",
    "AssetStatsResponseDto",
    "AssetTypeEnum",
    "AssetUploadAction",
    "AssetVisibility",
    "AudioCodec",
    "AuthStatusResponseDto",
    "AvatarUpdate",
    "BoolFilter",
    "BulkIdErrorReason",
    "BulkIdResponseDto",
    "BulkIdsDto",
    "CalendarHeatmapResponseDto",
    "CalendarHeatmapResponseDtoSeriesItem",
    "CalendarHeatmapType",
    "CastResponse",
    "CastUpdate",
    "ClusterGroupRequestResponseDto",
    "Colorspace",
    "ContributorCountResponseDto",
    "CqMode",
    "CreateProfileImageResponseDto",
    "CropParameters",
    "DatabaseBackupDto",
    "DatabaseBackupListResponseDto",
    "DateFilter",
    "DateFilterNullable",
    "DownloadArchiveInfo",
    "DownloadResponse",
    "DownloadResponseDto",
    "DownloadUpdate",
    "DuplicateResolveGroupDto",
    "DuplicateResponseDto",
    "EmailNotificationsResponse",
    "EmailNotificationsUpdate",
    "EnumFilterAssetType",
    "EnumFilterAssetVisibility",
    "ExifResponseDto",
    "FoldersResponse",
    "FoldersUpdate",
    "HlsVideoResolution",
    "IdFilter",
    "IdFilterNullable",
    "IdsFilter",
    "ImageFormat",
    "IntegrityReport",
    "IntegrityReportResponseDto",
    "IntegrityReportResponseDtoItemsItem",
    "IntegrityReportSummaryResponseDto",
    "JobName",
    "LibraryResponseDto",
    "LibraryStatsResponseDto",
    "LicenseKeyDto",
    "LicenseResponseDto",
    "LogLevel",
    "LoginResponseDto",
    "LogoutResponseDto",
    "MaintenanceAction",
    "MaintenanceAuthDto",
    "MaintenanceDetectInstallResponseDto",
    "MaintenanceDetectInstallStorageFolderDto",
    "MaintenanceStatusResponseDto",
    "ManualJobName",
    "MapMarkerResponseDto",
    "MapReverseGeocodeResponseDto",
    "MemoriesResponse",
    "MemoriesUpdate",
    "MemoryDataDto",
    "MemoryResponseDto",
    "MemorySearchOrder",
    "MemoryStatisticsResponseDto",
    "MemoryType",
    "MergePersonDto",
    "MirrorAxis",
    "MirrorParameters",
    "NotificationDto",
    "NotificationLevel",
    "NotificationType",
    "NumberFilter",
    "NumberFilterNullable",
    "OAuthAuthorizeResponseDto",
    "OAuthBackchannelLogoutDto",
    "OAuthCallbackDto",
    "OAuthTokenEndpointAuthMethod",
    "OnboardingResponseDto",
    "PartnerDirection",
    "PartnerResponseDto",
    "PeopleResponse",
    "PeopleResponseDto",
    "PeopleUpdate",
    "PeopleUpdateItem",
    "Permission",
    "PersonResponseDto",
    "PersonStatisticsResponseDto",
    "PlacesResponseDto",
    "PluginMethodResponseDto",
    "PluginMethodResponseDtoSchema",
    "PluginResponseDto",
    "PluginTemplateResponseDto",
    "PluginTemplateStepResponseDto",
    "PublicConfigDto",
    "PublicConfigOAuthDto",
    "PublicConfigPasswordLoginDto",
    "PublicConfigServerDto",
    "PublicConfigThemeDto",
    "PurchaseResponse",
    "PurchaseUpdate",
    "QueueCommand",
    "QueueJobResponseDto",
    "QueueJobStatus",
    "QueueName",
    "QueueResponseDto",
    "QueueResponseLegacyDto",
    "QueueStatisticsDto",
    "QueueStatusLegacyDto",
    "QueuesResponseLegacyDto",
    "RatingsResponse",
    "RatingsUpdate",
    "ReactionLevel",
    "ReactionType",
    "RecentlyAddedResponse",
    "RecentlyAddedUpdate",
    "ReleaseChannel",
    "ReleaseEventV1",
    "ReleaseType",
    "ReverseGeocodingStateResponseDto",
    "RotateParameters",
    "SearchAlbumResponseDto",
    "SearchAssetResponseDto",
    "SearchExploreItem",
    "SearchExploreResponseDto",
    "SearchFacetCountResponseDto",
    "SearchFacetResponseDto",
    "SearchFilter",
    "SearchFilterBranch",
    "SearchOrder",
    "SearchOrderField",
    "SearchResponseDto",
    "SearchStatisticsResponseDto",
    "SearchSuggestionType",
    "ServerAboutResponseDto",
    "ServerApkLinksDto",
    "ServerConfigDto",
    "ServerFeaturesDto",
    "ServerMediaTypesResponseDto",
    "ServerPingResponse",
    "ServerStatsResponseDto",
    "ServerStorageResponseDto",
    "ServerVersionHistoryResponseDto",
    "ServerVersionResponseDto",
    "SessionCreateResponseDto",
    "SessionResponseDto",
    "SharedLinkResponseDto",
    "SharedLinkType",
    "SharedLinksResponse",
    "SharedLinksUpdate",
    "SourceType",
    "StackResponseDto",
    "StorageFolder",
    "StringFilter",
    "StringFilterNullable",
    "StringPatternFilter",
    "StringSimilarityFilter",
    "SyncAckDto",
    "SyncAckV1",
    "SyncAlbumDeleteV1",
    "SyncAlbumToAssetDeleteV1",
    "SyncAlbumToAssetV1",
    "SyncAlbumUserDeleteV1",
    "SyncAlbumUserV1",
    "SyncAlbumV1",
    "SyncAlbumV2",
    "SyncAssetDeleteV1",
    "SyncAssetEditDeleteV1",
    "SyncAssetEditV1",
    "SyncAssetExifV1",
    "SyncAssetFaceDeleteV1",
    "SyncAssetFaceV1",
    "SyncAssetFaceV3",
    "SyncAssetMetadataDeleteV1",
    "SyncAssetMetadataV1",
    "SyncAssetOcrDeleteV1",
    "SyncAssetOcrV1",
    "SyncAssetV1",
    "SyncAssetV2",
    "SyncAuthUserV1",
    "SyncAuthUserV2",
    "SyncCompleteV1",
    "SyncEntityType",
    "SyncMemoryAssetDeleteV1",
    "SyncMemoryAssetV1",
    "SyncMemoryDeleteV1",
    "SyncMemoryV1",
    "SyncPartnerDeleteV1",
    "SyncPartnerV1",
    "SyncPersonDeleteV1",
    "SyncPersonV1",
    "SyncRequestType",
    "SyncResetV1",
    "SyncStackDeleteV1",
    "SyncStackV1",
    "SyncUserDeleteV1",
    "SyncUserMetadataDeleteV1",
    "SyncUserMetadataV1",
    "SyncUserV1",
    "SystemConfigTemplateStorageOptionDto",
    "TagBulkAssetsResponseDto",
    "TagResponseDto",
    "TagsResponse",
    "TagsUpdate",
    "TemplateResponseDto",
    "TestEmailResponseDto",
    "TimeBucketAssetResponseDto",
    "TimeBucketsResponseDto",
    "ToneMapping",
    "TranscodeHwAccel",
    "TranscodePolicy",
    "TrashResponseDto",
    "UsageByUserDto",
    "UserAdminResponseDto",
    "UserAvatarColor",
    "UserConfigClipDto",
    "UserConfigDto",
    "UserConfigDuplicateDetectionDto",
    "UserConfigFFmpegDto",
    "UserConfigFFmpegRealtimeDto",
    "UserConfigFacialRecognitionDto",
    "UserConfigGeneratedFullsizeImageDto",
    "UserConfigGeneratedImageDto",
    "UserConfigImageDto",
    "UserConfigMachineLearningDto",
    "UserConfigMapDto",
    "UserConfigOAuthDto",
    "UserConfigOcrDto",
    "UserConfigPasswordLoginDto",
    "UserConfigReverseGeocodingDto",
    "UserConfigServerDto",
    "UserConfigThemeDto",
    "UserConfigTrashDto",
    "UserConfigUserDto",
    "UserLicense",
    "UserMetadataKey",
    "UserPreferencesResponseDto",
    "UserPreferencesUpdateDto",
    "UserResponseDto",
    "UserStatus",
    "ValidateAccessTokenResponseDto",
    "ValidateLibraryImportPathResponseDto",
    "ValidateLibraryResponseDto",
    "VersionCheckStateResponseDto",
    "VideoCodec",
    "VideoContainer",
    "WorkflowLogEntryDto",
    "WorkflowLogEntryDtoLastStep",
    "WorkflowResponseDto",
    "WorkflowResult",
    "WorkflowShareResponseDto",
    "WorkflowShareStepDto",
    "WorkflowStepDto",
    "WorkflowTrigger",
    "WorkflowTriggerResponseDto",
    "WorkflowType",
]
