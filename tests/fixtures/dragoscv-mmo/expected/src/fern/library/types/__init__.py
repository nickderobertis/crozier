



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .library_add_playlist_tracks_response import LibraryAddPlaylistTracksResponse
    from .library_analyze_batches_response import LibraryAnalyzeBatchesResponse
    from .library_analyze_cancel_batch_response import LibraryAnalyzeCancelBatchResponse
    from .library_analyze_cancel_job_response import LibraryAnalyzeCancelJobResponse
    from .library_analyze_clear_completed_request_filter import LibraryAnalyzeClearCompletedRequestFilter
    from .library_analyze_clear_completed_response import LibraryAnalyzeClearCompletedResponse
    from .library_analyze_clear_completed_response_filter import LibraryAnalyzeClearCompletedResponseFilter
    from .library_analyze_clear_queue_response import LibraryAnalyzeClearQueueResponse
    from .library_analyze_get_job_response import LibraryAnalyzeGetJobResponse
    from .library_analyze_gpu_install_request_target import LibraryAnalyzeGpuInstallRequestTarget
    from .library_analyze_gpu_install_response import LibraryAnalyzeGpuInstallResponse
    from .library_analyze_logs_response import LibraryAnalyzeLogsResponse
    from .library_analyze_pause_response import LibraryAnalyzePauseResponse
    from .library_analyze_remove_completed_response import LibraryAnalyzeRemoveCompletedResponse
    from .library_analyze_restart_response import LibraryAnalyzeRestartResponse
    from .library_analyze_resume_response import LibraryAnalyzeResumeResponse
    from .library_analyze_resync_response import LibraryAnalyzeResyncResponse
    from .library_analyze_retry_all_failed_response import LibraryAnalyzeRetryAllFailedResponse
    from .library_analyze_retry_failed_response import LibraryAnalyzeRetryFailedResponse
    from .library_analyze_retry_job_response import LibraryAnalyzeRetryJobResponse
    from .library_analyze_tracks_response import LibraryAnalyzeTracksResponse
    from .library_clean_rekordbox_drive_response import LibraryCleanRekordboxDriveResponse
    from .library_create_download_response import LibraryCreateDownloadResponse
    from .library_create_playlist_response import LibraryCreatePlaylistResponse
    from .library_get_track_response import LibraryGetTrackResponse
    from .library_hide_tracks_response import LibraryHideTracksResponse
    from .library_ingest_tracks_response import LibraryIngestTracksResponse
    from .library_list_downloads_response import LibraryListDownloadsResponse
    from .library_list_drives_response import LibraryListDrivesResponse
    from .library_list_genres_response import LibraryListGenresResponse
    from .library_list_keys_response import LibraryListKeysResponse
    from .library_list_playlist_tracks_response import LibraryListPlaylistTracksResponse
    from .library_list_playlist_tracks_response_tracks_item import LibraryListPlaylistTracksResponseTracksItem
    from .library_list_playlists_response import LibraryListPlaylistsResponse
    from .library_list_playlists_response_playlists_item import LibraryListPlaylistsResponsePlaylistsItem
    from .library_list_saved_drives_response import LibraryListSavedDrivesResponse
    from .library_list_scan_logs_response import LibraryListScanLogsResponse
    from .library_list_tags_response import LibraryListTagsResponse
    from .library_list_tracks_request_order import LibraryListTracksRequestOrder
    from .library_list_tracks_request_sort import LibraryListTracksRequestSort
    from .library_list_tracks_response import LibraryListTracksResponse
    from .library_rekordbox_export_request_auto_crates_item import LibraryRekordboxExportRequestAutoCratesItem
    from .library_rekordbox_export_request_transcode import LibraryRekordboxExportRequestTranscode
    from .library_reorder_playlist_response import LibraryReorderPlaylistResponse
    from .library_save_drive_response import LibrarySaveDriveResponse
    from .library_toggle_track_favorite_response import LibraryToggleTrackFavoriteResponse
    from .library_usb_copy_response import LibraryUsbCopyResponse
_dynamic_imports: typing.Dict[str, str] = {
    "LibraryAddPlaylistTracksResponse": ".library_add_playlist_tracks_response",
    "LibraryAnalyzeBatchesResponse": ".library_analyze_batches_response",
    "LibraryAnalyzeCancelBatchResponse": ".library_analyze_cancel_batch_response",
    "LibraryAnalyzeCancelJobResponse": ".library_analyze_cancel_job_response",
    "LibraryAnalyzeClearCompletedRequestFilter": ".library_analyze_clear_completed_request_filter",
    "LibraryAnalyzeClearCompletedResponse": ".library_analyze_clear_completed_response",
    "LibraryAnalyzeClearCompletedResponseFilter": ".library_analyze_clear_completed_response_filter",
    "LibraryAnalyzeClearQueueResponse": ".library_analyze_clear_queue_response",
    "LibraryAnalyzeGetJobResponse": ".library_analyze_get_job_response",
    "LibraryAnalyzeGpuInstallRequestTarget": ".library_analyze_gpu_install_request_target",
    "LibraryAnalyzeGpuInstallResponse": ".library_analyze_gpu_install_response",
    "LibraryAnalyzeLogsResponse": ".library_analyze_logs_response",
    "LibraryAnalyzePauseResponse": ".library_analyze_pause_response",
    "LibraryAnalyzeRemoveCompletedResponse": ".library_analyze_remove_completed_response",
    "LibraryAnalyzeRestartResponse": ".library_analyze_restart_response",
    "LibraryAnalyzeResumeResponse": ".library_analyze_resume_response",
    "LibraryAnalyzeResyncResponse": ".library_analyze_resync_response",
    "LibraryAnalyzeRetryAllFailedResponse": ".library_analyze_retry_all_failed_response",
    "LibraryAnalyzeRetryFailedResponse": ".library_analyze_retry_failed_response",
    "LibraryAnalyzeRetryJobResponse": ".library_analyze_retry_job_response",
    "LibraryAnalyzeTracksResponse": ".library_analyze_tracks_response",
    "LibraryCleanRekordboxDriveResponse": ".library_clean_rekordbox_drive_response",
    "LibraryCreateDownloadResponse": ".library_create_download_response",
    "LibraryCreatePlaylistResponse": ".library_create_playlist_response",
    "LibraryGetTrackResponse": ".library_get_track_response",
    "LibraryHideTracksResponse": ".library_hide_tracks_response",
    "LibraryIngestTracksResponse": ".library_ingest_tracks_response",
    "LibraryListDownloadsResponse": ".library_list_downloads_response",
    "LibraryListDrivesResponse": ".library_list_drives_response",
    "LibraryListGenresResponse": ".library_list_genres_response",
    "LibraryListKeysResponse": ".library_list_keys_response",
    "LibraryListPlaylistTracksResponse": ".library_list_playlist_tracks_response",
    "LibraryListPlaylistTracksResponseTracksItem": ".library_list_playlist_tracks_response_tracks_item",
    "LibraryListPlaylistsResponse": ".library_list_playlists_response",
    "LibraryListPlaylistsResponsePlaylistsItem": ".library_list_playlists_response_playlists_item",
    "LibraryListSavedDrivesResponse": ".library_list_saved_drives_response",
    "LibraryListScanLogsResponse": ".library_list_scan_logs_response",
    "LibraryListTagsResponse": ".library_list_tags_response",
    "LibraryListTracksRequestOrder": ".library_list_tracks_request_order",
    "LibraryListTracksRequestSort": ".library_list_tracks_request_sort",
    "LibraryListTracksResponse": ".library_list_tracks_response",
    "LibraryRekordboxExportRequestAutoCratesItem": ".library_rekordbox_export_request_auto_crates_item",
    "LibraryRekordboxExportRequestTranscode": ".library_rekordbox_export_request_transcode",
    "LibraryReorderPlaylistResponse": ".library_reorder_playlist_response",
    "LibrarySaveDriveResponse": ".library_save_drive_response",
    "LibraryToggleTrackFavoriteResponse": ".library_toggle_track_favorite_response",
    "LibraryUsbCopyResponse": ".library_usb_copy_response",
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
    "LibraryAddPlaylistTracksResponse",
    "LibraryAnalyzeBatchesResponse",
    "LibraryAnalyzeCancelBatchResponse",
    "LibraryAnalyzeCancelJobResponse",
    "LibraryAnalyzeClearCompletedRequestFilter",
    "LibraryAnalyzeClearCompletedResponse",
    "LibraryAnalyzeClearCompletedResponseFilter",
    "LibraryAnalyzeClearQueueResponse",
    "LibraryAnalyzeGetJobResponse",
    "LibraryAnalyzeGpuInstallRequestTarget",
    "LibraryAnalyzeGpuInstallResponse",
    "LibraryAnalyzeLogsResponse",
    "LibraryAnalyzePauseResponse",
    "LibraryAnalyzeRemoveCompletedResponse",
    "LibraryAnalyzeRestartResponse",
    "LibraryAnalyzeResumeResponse",
    "LibraryAnalyzeResyncResponse",
    "LibraryAnalyzeRetryAllFailedResponse",
    "LibraryAnalyzeRetryFailedResponse",
    "LibraryAnalyzeRetryJobResponse",
    "LibraryAnalyzeTracksResponse",
    "LibraryCleanRekordboxDriveResponse",
    "LibraryCreateDownloadResponse",
    "LibraryCreatePlaylistResponse",
    "LibraryGetTrackResponse",
    "LibraryHideTracksResponse",
    "LibraryIngestTracksResponse",
    "LibraryListDownloadsResponse",
    "LibraryListDrivesResponse",
    "LibraryListGenresResponse",
    "LibraryListKeysResponse",
    "LibraryListPlaylistTracksResponse",
    "LibraryListPlaylistTracksResponseTracksItem",
    "LibraryListPlaylistsResponse",
    "LibraryListPlaylistsResponsePlaylistsItem",
    "LibraryListSavedDrivesResponse",
    "LibraryListScanLogsResponse",
    "LibraryListTagsResponse",
    "LibraryListTracksRequestOrder",
    "LibraryListTracksRequestSort",
    "LibraryListTracksResponse",
    "LibraryRekordboxExportRequestAutoCratesItem",
    "LibraryRekordboxExportRequestTranscode",
    "LibraryReorderPlaylistResponse",
    "LibrarySaveDriveResponse",
    "LibraryToggleTrackFavoriteResponse",
    "LibraryUsbCopyResponse",
]
