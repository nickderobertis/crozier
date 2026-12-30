



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        LibraryAddPlaylistTracksResponse,
        LibraryAnalyzeBatchesResponse,
        LibraryAnalyzeCancelBatchResponse,
        LibraryAnalyzeCancelJobResponse,
        LibraryAnalyzeClearCompletedRequestFilter,
        LibraryAnalyzeClearCompletedResponse,
        LibraryAnalyzeClearCompletedResponseFilter,
        LibraryAnalyzeClearQueueResponse,
        LibraryAnalyzeGetJobResponse,
        LibraryAnalyzeGpuInstallRequestTarget,
        LibraryAnalyzeGpuInstallResponse,
        LibraryAnalyzeLogsResponse,
        LibraryAnalyzePauseResponse,
        LibraryAnalyzeRemoveCompletedResponse,
        LibraryAnalyzeRestartResponse,
        LibraryAnalyzeResumeResponse,
        LibraryAnalyzeResyncResponse,
        LibraryAnalyzeRetryAllFailedResponse,
        LibraryAnalyzeRetryFailedResponse,
        LibraryAnalyzeRetryJobResponse,
        LibraryAnalyzeTracksResponse,
        LibraryCleanRekordboxDriveResponse,
        LibraryCreateDownloadResponse,
        LibraryCreatePlaylistResponse,
        LibraryGetTrackResponse,
        LibraryHideTracksResponse,
        LibraryIngestTracksResponse,
        LibraryListDownloadsResponse,
        LibraryListDrivesResponse,
        LibraryListGenresResponse,
        LibraryListKeysResponse,
        LibraryListPlaylistTracksResponse,
        LibraryListPlaylistTracksResponseTracksItem,
        LibraryListPlaylistsResponse,
        LibraryListPlaylistsResponsePlaylistsItem,
        LibraryListSavedDrivesResponse,
        LibraryListScanLogsResponse,
        LibraryListTagsResponse,
        LibraryListTracksRequestOrder,
        LibraryListTracksRequestSort,
        LibraryListTracksResponse,
        LibraryRekordboxExportRequestAutoCratesItem,
        LibraryRekordboxExportRequestTranscode,
        LibraryReorderPlaylistResponse,
        LibrarySaveDriveResponse,
        LibraryToggleTrackFavoriteResponse,
        LibraryUsbCopyResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "LibraryAddPlaylistTracksResponse": ".types",
    "LibraryAnalyzeBatchesResponse": ".types",
    "LibraryAnalyzeCancelBatchResponse": ".types",
    "LibraryAnalyzeCancelJobResponse": ".types",
    "LibraryAnalyzeClearCompletedRequestFilter": ".types",
    "LibraryAnalyzeClearCompletedResponse": ".types",
    "LibraryAnalyzeClearCompletedResponseFilter": ".types",
    "LibraryAnalyzeClearQueueResponse": ".types",
    "LibraryAnalyzeGetJobResponse": ".types",
    "LibraryAnalyzeGpuInstallRequestTarget": ".types",
    "LibraryAnalyzeGpuInstallResponse": ".types",
    "LibraryAnalyzeLogsResponse": ".types",
    "LibraryAnalyzePauseResponse": ".types",
    "LibraryAnalyzeRemoveCompletedResponse": ".types",
    "LibraryAnalyzeRestartResponse": ".types",
    "LibraryAnalyzeResumeResponse": ".types",
    "LibraryAnalyzeResyncResponse": ".types",
    "LibraryAnalyzeRetryAllFailedResponse": ".types",
    "LibraryAnalyzeRetryFailedResponse": ".types",
    "LibraryAnalyzeRetryJobResponse": ".types",
    "LibraryAnalyzeTracksResponse": ".types",
    "LibraryCleanRekordboxDriveResponse": ".types",
    "LibraryCreateDownloadResponse": ".types",
    "LibraryCreatePlaylistResponse": ".types",
    "LibraryGetTrackResponse": ".types",
    "LibraryHideTracksResponse": ".types",
    "LibraryIngestTracksResponse": ".types",
    "LibraryListDownloadsResponse": ".types",
    "LibraryListDrivesResponse": ".types",
    "LibraryListGenresResponse": ".types",
    "LibraryListKeysResponse": ".types",
    "LibraryListPlaylistTracksResponse": ".types",
    "LibraryListPlaylistTracksResponseTracksItem": ".types",
    "LibraryListPlaylistsResponse": ".types",
    "LibraryListPlaylistsResponsePlaylistsItem": ".types",
    "LibraryListSavedDrivesResponse": ".types",
    "LibraryListScanLogsResponse": ".types",
    "LibraryListTagsResponse": ".types",
    "LibraryListTracksRequestOrder": ".types",
    "LibraryListTracksRequestSort": ".types",
    "LibraryListTracksResponse": ".types",
    "LibraryRekordboxExportRequestAutoCratesItem": ".types",
    "LibraryRekordboxExportRequestTranscode": ".types",
    "LibraryReorderPlaylistResponse": ".types",
    "LibrarySaveDriveResponse": ".types",
    "LibraryToggleTrackFavoriteResponse": ".types",
    "LibraryUsbCopyResponse": ".types",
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
