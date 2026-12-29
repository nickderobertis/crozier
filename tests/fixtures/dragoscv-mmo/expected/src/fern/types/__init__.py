



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .analyze_category import AnalyzeCategory
    from .analyze_job import AnalyzeJob
    from .analyze_options import AnalyzeOptions
    from .analyze_options_meta_fields import AnalyzeOptionsMetaFields
    from .analyzer_health_report import AnalyzerHealthReport
    from .analyzer_log_entry import AnalyzerLogEntry
    from .analyzer_log_entry_level import AnalyzerLogEntryLevel
    from .analyzer_status import AnalyzerStatus
    from .analyzer_status_completed_item import AnalyzerStatusCompletedItem
    from .annotated_drive import AnnotatedDrive
    from .audio_backend import AudioBackend
    from .audio_device import AudioDevice
    from .audio_track import AudioTrack
    from .authorized_audio_device import AuthorizedAudioDevice
    from .authorized_audio_device_direction import AuthorizedAudioDeviceDirection
    from .availability import Availability
    from .availability_source import AvailabilitySource
    from .backend_device_group import BackendDeviceGroup
    from .backend_info import BackendInfo
    from .bad_request_error_body import BadRequestErrorBody
    from .batch_summary import BatchSummary
    from .batch_summary_state import BatchSummaryState
    from .cast_device import CastDevice
    from .cast_device_kind import CastDeviceKind
    from .category_or_all import CategoryOrAll
    from .companion_metrics import CompanionMetrics
    from .companion_metrics_scan_jobs import CompanionMetricsScanJobs
    from .companion_metrics_watchers import CompanionMetricsWatchers
    from .dlna_status import DlnaStatus
    from .download import Download
    from .drive import Drive
    from .drive_info import DriveInfo
    from .drive_info_type import DriveInfoType
    from .drive_type import DriveType
    from .dsp_status import DspStatus
    from .engine_config import EngineConfig
    from .engine_metrics import EngineMetrics
    from .engine_status import EngineStatus
    from .engine_status_id import EngineStatusId
    from .error import Error
    from .folder_config import FolderConfig
    from .folder_kind import FolderKind
    from .fs_entry import FsEntry
    from .fs_listing import FsListing
    from .gpu_info import GpuInfo
    from .gpu_info_recommendation import GpuInfoRecommendation
    from .ha_status import HaStatus
    from .health import Health
    from .health_status import HealthStatus
    from .home_row import HomeRow
    from .home_row_kind import HomeRowKind
    from .home_row_title import HomeRowTitle
    from .internal_server_error_body import InternalServerErrorBody
    from .job_ref import JobRef
    from .lane_status import LaneStatus
    from .launch_data import LaunchData
    from .launch_data_android import LaunchDataAndroid
    from .launch_data_tizen import LaunchDataTizen
    from .library_index import LibraryIndex
    from .library_index_row import LibraryIndexRow
    from .library_stats import LibraryStats
    from .library_stats_bpm_ranges_item import LibraryStatsBpmRangesItem
    from .library_stats_energy_stats_item import LibraryStatsEnergyStatsItem
    from .library_stats_format_stats_item import LibraryStatsFormatStatsItem
    from .library_stats_genre_stats_item import LibraryStatsGenreStatsItem
    from .library_stats_health import LibraryStatsHealth
    from .library_stats_key_stats_item import LibraryStatsKeyStatsItem
    from .media_etag import MediaEtag
    from .media_home import MediaHome
    from .media_kind import MediaKind
    from .media_search_page import MediaSearchPage
    from .media_status import MediaStatus
    from .media_status_sync import MediaStatusSync
    from .media_sync_result import MediaSyncResult
    from .media_sync_result_status import MediaSyncResultStatus
    from .media_sync_result_status_one import MediaSyncResultStatusOne
    from .media_title_response import MediaTitleResponse
    from .native_backend_group import NativeBackendGroup
    from .not_found_error_body import NotFoundErrorBody
    from .offer import Offer
    from .offer_type import OfferType
    from .ok import Ok
    from .pair_approve_request import PairApproveRequest
    from .pair_approve_response import PairApproveResponse
    from .pair_info import PairInfo
    from .pair_pending import PairPending
    from .pair_poll_response import PairPollResponse
    from .pair_request_response import PairRequestResponse
    from .pair_status import PairStatus
    from .parsed_filename import ParsedFilename
    from .party_member import PartyMember
    from .party_room_state import PartyRoomState
    from .person import Person
    from .pitch_info import PitchInfo
    from .playlist import Playlist
    from .plugin_chain_step import PluginChainStep
    from .plugin_chain_step_params_value import PluginChainStepParamsValue
    from .plugin_descriptor import PluginDescriptor
    from .plugin_parameter import PluginParameter
    from .plugin_render_status import PluginRenderStatus
    from .plugin_scan_result import PluginScanResult
    from .plugin_scan_result_failures_item import PluginScanResultFailuresItem
    from .pre_remux_job import PreRemuxJob
    from .pre_remux_job_status import PreRemuxJobStatus
    from .progress_entry import ProgressEntry
    from .progress_input import ProgressInput
    from .progress_list import ProgressList
    from .project_asset import ProjectAsset
    from .provider_catalog import ProviderCatalog
    from .provider_catalog_providers_item import ProviderCatalogProvidersItem
    from .queued_job import QueuedJob
    from .rekordbox_drive_status import RekordboxDriveStatus
    from .render_job import RenderJob
    from .render_job_format import RenderJobFormat
    from .render_job_mode import RenderJobMode
    from .render_stage import RenderStage
    from .saved_drive import SavedDrive
    from .scale_config import ScaleConfig
    from .scan_folder import ScanFolder
    from .scan_job import ScanJob
    from .scan_job_kind import ScanJobKind
    from .scan_job_origin import ScanJobOrigin
    from .scan_job_status import ScanJobStatus
    from .scan_log import ScanLog
    from .server_info import ServerInfo
    from .service_unavailable_error_body import ServiceUnavailableErrorBody
    from .subsonic_response import SubsonicResponse
    from .subsonic_response_subsonic_response import SubsonicResponseSubsonicResponse
    from .subsonic_response_subsonic_response_error import SubsonicResponseSubsonicResponseError
    from .subsonic_response_subsonic_response_status import SubsonicResponseSubsonicResponseStatus
    from .subtitle_result import SubtitleResult
    from .subtitle_result_provider import SubtitleResultProvider
    from .subtitle_track import SubtitleTrack
    from .success import Success
    from .sync_change import SyncChange
    from .sync_change_entity import SyncChangeEntity
    from .sync_change_op import SyncChangeOp
    from .time_range import TimeRange
    from .title_card import TitleCard
    from .title_details import TitleDetails
    from .title_details_genres_item import TitleDetailsGenresItem
    from .title_details_keywords_item import TitleDetailsKeywordsItem
    from .title_details_videos_item import TitleDetailsVideosItem
    from .too_many_requests_error_body import TooManyRequestsErrorBody
    from .track import Track
    from .track_play import TrackPlay
    from .video_file import VideoFile
    from .video_file_hdr import VideoFileHdr
    from .video_flags import VideoFlags
    from .video_info import VideoInfo
    from .video_scan_result import VideoScanResult
    from .voice_analyze_request import VoiceAnalyzeRequest
    from .voice_engine import VoiceEngine
    from .voice_health import VoiceHealth
    from .voice_health_engines import VoiceHealthEngines
    from .voice_meta import VoiceMeta
    from .voice_render_result import VoiceRenderResult
    from .watch_event import WatchEvent
    from .watch_event_kind import WatchEventKind
    from .watcher_status import WatcherStatus
_dynamic_imports: typing.Dict[str, str] = {
    "AnalyzeCategory": ".analyze_category",
    "AnalyzeJob": ".analyze_job",
    "AnalyzeOptions": ".analyze_options",
    "AnalyzeOptionsMetaFields": ".analyze_options_meta_fields",
    "AnalyzerHealthReport": ".analyzer_health_report",
    "AnalyzerLogEntry": ".analyzer_log_entry",
    "AnalyzerLogEntryLevel": ".analyzer_log_entry_level",
    "AnalyzerStatus": ".analyzer_status",
    "AnalyzerStatusCompletedItem": ".analyzer_status_completed_item",
    "AnnotatedDrive": ".annotated_drive",
    "AudioBackend": ".audio_backend",
    "AudioDevice": ".audio_device",
    "AudioTrack": ".audio_track",
    "AuthorizedAudioDevice": ".authorized_audio_device",
    "AuthorizedAudioDeviceDirection": ".authorized_audio_device_direction",
    "Availability": ".availability",
    "AvailabilitySource": ".availability_source",
    "BackendDeviceGroup": ".backend_device_group",
    "BackendInfo": ".backend_info",
    "BadRequestErrorBody": ".bad_request_error_body",
    "BatchSummary": ".batch_summary",
    "BatchSummaryState": ".batch_summary_state",
    "CastDevice": ".cast_device",
    "CastDeviceKind": ".cast_device_kind",
    "CategoryOrAll": ".category_or_all",
    "CompanionMetrics": ".companion_metrics",
    "CompanionMetricsScanJobs": ".companion_metrics_scan_jobs",
    "CompanionMetricsWatchers": ".companion_metrics_watchers",
    "DlnaStatus": ".dlna_status",
    "Download": ".download",
    "Drive": ".drive",
    "DriveInfo": ".drive_info",
    "DriveInfoType": ".drive_info_type",
    "DriveType": ".drive_type",
    "DspStatus": ".dsp_status",
    "EngineConfig": ".engine_config",
    "EngineMetrics": ".engine_metrics",
    "EngineStatus": ".engine_status",
    "EngineStatusId": ".engine_status_id",
    "Error": ".error",
    "FolderConfig": ".folder_config",
    "FolderKind": ".folder_kind",
    "FsEntry": ".fs_entry",
    "FsListing": ".fs_listing",
    "GpuInfo": ".gpu_info",
    "GpuInfoRecommendation": ".gpu_info_recommendation",
    "HaStatus": ".ha_status",
    "Health": ".health",
    "HealthStatus": ".health_status",
    "HomeRow": ".home_row",
    "HomeRowKind": ".home_row_kind",
    "HomeRowTitle": ".home_row_title",
    "InternalServerErrorBody": ".internal_server_error_body",
    "JobRef": ".job_ref",
    "LaneStatus": ".lane_status",
    "LaunchData": ".launch_data",
    "LaunchDataAndroid": ".launch_data_android",
    "LaunchDataTizen": ".launch_data_tizen",
    "LibraryIndex": ".library_index",
    "LibraryIndexRow": ".library_index_row",
    "LibraryStats": ".library_stats",
    "LibraryStatsBpmRangesItem": ".library_stats_bpm_ranges_item",
    "LibraryStatsEnergyStatsItem": ".library_stats_energy_stats_item",
    "LibraryStatsFormatStatsItem": ".library_stats_format_stats_item",
    "LibraryStatsGenreStatsItem": ".library_stats_genre_stats_item",
    "LibraryStatsHealth": ".library_stats_health",
    "LibraryStatsKeyStatsItem": ".library_stats_key_stats_item",
    "MediaEtag": ".media_etag",
    "MediaHome": ".media_home",
    "MediaKind": ".media_kind",
    "MediaSearchPage": ".media_search_page",
    "MediaStatus": ".media_status",
    "MediaStatusSync": ".media_status_sync",
    "MediaSyncResult": ".media_sync_result",
    "MediaSyncResultStatus": ".media_sync_result_status",
    "MediaSyncResultStatusOne": ".media_sync_result_status_one",
    "MediaTitleResponse": ".media_title_response",
    "NativeBackendGroup": ".native_backend_group",
    "NotFoundErrorBody": ".not_found_error_body",
    "Offer": ".offer",
    "OfferType": ".offer_type",
    "Ok": ".ok",
    "PairApproveRequest": ".pair_approve_request",
    "PairApproveResponse": ".pair_approve_response",
    "PairInfo": ".pair_info",
    "PairPending": ".pair_pending",
    "PairPollResponse": ".pair_poll_response",
    "PairRequestResponse": ".pair_request_response",
    "PairStatus": ".pair_status",
    "ParsedFilename": ".parsed_filename",
    "PartyMember": ".party_member",
    "PartyRoomState": ".party_room_state",
    "Person": ".person",
    "PitchInfo": ".pitch_info",
    "Playlist": ".playlist",
    "PluginChainStep": ".plugin_chain_step",
    "PluginChainStepParamsValue": ".plugin_chain_step_params_value",
    "PluginDescriptor": ".plugin_descriptor",
    "PluginParameter": ".plugin_parameter",
    "PluginRenderStatus": ".plugin_render_status",
    "PluginScanResult": ".plugin_scan_result",
    "PluginScanResultFailuresItem": ".plugin_scan_result_failures_item",
    "PreRemuxJob": ".pre_remux_job",
    "PreRemuxJobStatus": ".pre_remux_job_status",
    "ProgressEntry": ".progress_entry",
    "ProgressInput": ".progress_input",
    "ProgressList": ".progress_list",
    "ProjectAsset": ".project_asset",
    "ProviderCatalog": ".provider_catalog",
    "ProviderCatalogProvidersItem": ".provider_catalog_providers_item",
    "QueuedJob": ".queued_job",
    "RekordboxDriveStatus": ".rekordbox_drive_status",
    "RenderJob": ".render_job",
    "RenderJobFormat": ".render_job_format",
    "RenderJobMode": ".render_job_mode",
    "RenderStage": ".render_stage",
    "SavedDrive": ".saved_drive",
    "ScaleConfig": ".scale_config",
    "ScanFolder": ".scan_folder",
    "ScanJob": ".scan_job",
    "ScanJobKind": ".scan_job_kind",
    "ScanJobOrigin": ".scan_job_origin",
    "ScanJobStatus": ".scan_job_status",
    "ScanLog": ".scan_log",
    "ServerInfo": ".server_info",
    "ServiceUnavailableErrorBody": ".service_unavailable_error_body",
    "SubsonicResponse": ".subsonic_response",
    "SubsonicResponseSubsonicResponse": ".subsonic_response_subsonic_response",
    "SubsonicResponseSubsonicResponseError": ".subsonic_response_subsonic_response_error",
    "SubsonicResponseSubsonicResponseStatus": ".subsonic_response_subsonic_response_status",
    "SubtitleResult": ".subtitle_result",
    "SubtitleResultProvider": ".subtitle_result_provider",
    "SubtitleTrack": ".subtitle_track",
    "Success": ".success",
    "SyncChange": ".sync_change",
    "SyncChangeEntity": ".sync_change_entity",
    "SyncChangeOp": ".sync_change_op",
    "TimeRange": ".time_range",
    "TitleCard": ".title_card",
    "TitleDetails": ".title_details",
    "TitleDetailsGenresItem": ".title_details_genres_item",
    "TitleDetailsKeywordsItem": ".title_details_keywords_item",
    "TitleDetailsVideosItem": ".title_details_videos_item",
    "TooManyRequestsErrorBody": ".too_many_requests_error_body",
    "Track": ".track",
    "TrackPlay": ".track_play",
    "VideoFile": ".video_file",
    "VideoFileHdr": ".video_file_hdr",
    "VideoFlags": ".video_flags",
    "VideoInfo": ".video_info",
    "VideoScanResult": ".video_scan_result",
    "VoiceAnalyzeRequest": ".voice_analyze_request",
    "VoiceEngine": ".voice_engine",
    "VoiceHealth": ".voice_health",
    "VoiceHealthEngines": ".voice_health_engines",
    "VoiceMeta": ".voice_meta",
    "VoiceRenderResult": ".voice_render_result",
    "WatchEvent": ".watch_event",
    "WatchEventKind": ".watch_event_kind",
    "WatcherStatus": ".watcher_status",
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
    "AnalyzeCategory",
    "AnalyzeJob",
    "AnalyzeOptions",
    "AnalyzeOptionsMetaFields",
    "AnalyzerHealthReport",
    "AnalyzerLogEntry",
    "AnalyzerLogEntryLevel",
    "AnalyzerStatus",
    "AnalyzerStatusCompletedItem",
    "AnnotatedDrive",
    "AudioBackend",
    "AudioDevice",
    "AudioTrack",
    "AuthorizedAudioDevice",
    "AuthorizedAudioDeviceDirection",
    "Availability",
    "AvailabilitySource",
    "BackendDeviceGroup",
    "BackendInfo",
    "BadRequestErrorBody",
    "BatchSummary",
    "BatchSummaryState",
    "CastDevice",
    "CastDeviceKind",
    "CategoryOrAll",
    "CompanionMetrics",
    "CompanionMetricsScanJobs",
    "CompanionMetricsWatchers",
    "DlnaStatus",
    "Download",
    "Drive",
    "DriveInfo",
    "DriveInfoType",
    "DriveType",
    "DspStatus",
    "EngineConfig",
    "EngineMetrics",
    "EngineStatus",
    "EngineStatusId",
    "Error",
    "FolderConfig",
    "FolderKind",
    "FsEntry",
    "FsListing",
    "GpuInfo",
    "GpuInfoRecommendation",
    "HaStatus",
    "Health",
    "HealthStatus",
    "HomeRow",
    "HomeRowKind",
    "HomeRowTitle",
    "InternalServerErrorBody",
    "JobRef",
    "LaneStatus",
    "LaunchData",
    "LaunchDataAndroid",
    "LaunchDataTizen",
    "LibraryIndex",
    "LibraryIndexRow",
    "LibraryStats",
    "LibraryStatsBpmRangesItem",
    "LibraryStatsEnergyStatsItem",
    "LibraryStatsFormatStatsItem",
    "LibraryStatsGenreStatsItem",
    "LibraryStatsHealth",
    "LibraryStatsKeyStatsItem",
    "MediaEtag",
    "MediaHome",
    "MediaKind",
    "MediaSearchPage",
    "MediaStatus",
    "MediaStatusSync",
    "MediaSyncResult",
    "MediaSyncResultStatus",
    "MediaSyncResultStatusOne",
    "MediaTitleResponse",
    "NativeBackendGroup",
    "NotFoundErrorBody",
    "Offer",
    "OfferType",
    "Ok",
    "PairApproveRequest",
    "PairApproveResponse",
    "PairInfo",
    "PairPending",
    "PairPollResponse",
    "PairRequestResponse",
    "PairStatus",
    "ParsedFilename",
    "PartyMember",
    "PartyRoomState",
    "Person",
    "PitchInfo",
    "Playlist",
    "PluginChainStep",
    "PluginChainStepParamsValue",
    "PluginDescriptor",
    "PluginParameter",
    "PluginRenderStatus",
    "PluginScanResult",
    "PluginScanResultFailuresItem",
    "PreRemuxJob",
    "PreRemuxJobStatus",
    "ProgressEntry",
    "ProgressInput",
    "ProgressList",
    "ProjectAsset",
    "ProviderCatalog",
    "ProviderCatalogProvidersItem",
    "QueuedJob",
    "RekordboxDriveStatus",
    "RenderJob",
    "RenderJobFormat",
    "RenderJobMode",
    "RenderStage",
    "SavedDrive",
    "ScaleConfig",
    "ScanFolder",
    "ScanJob",
    "ScanJobKind",
    "ScanJobOrigin",
    "ScanJobStatus",
    "ScanLog",
    "ServerInfo",
    "ServiceUnavailableErrorBody",
    "SubsonicResponse",
    "SubsonicResponseSubsonicResponse",
    "SubsonicResponseSubsonicResponseError",
    "SubsonicResponseSubsonicResponseStatus",
    "SubtitleResult",
    "SubtitleResultProvider",
    "SubtitleTrack",
    "Success",
    "SyncChange",
    "SyncChangeEntity",
    "SyncChangeOp",
    "TimeRange",
    "TitleCard",
    "TitleDetails",
    "TitleDetailsGenresItem",
    "TitleDetailsKeywordsItem",
    "TitleDetailsVideosItem",
    "TooManyRequestsErrorBody",
    "Track",
    "TrackPlay",
    "VideoFile",
    "VideoFileHdr",
    "VideoFlags",
    "VideoInfo",
    "VideoScanResult",
    "VoiceAnalyzeRequest",
    "VoiceEngine",
    "VoiceHealth",
    "VoiceHealthEngines",
    "VoiceMeta",
    "VoiceRenderResult",
    "WatchEvent",
    "WatchEventKind",
    "WatcherStatus",
]
