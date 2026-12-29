



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .album_chapter import AlbumChapter
    from .album_media import AlbumMedia
    from .album_meta import AlbumMeta
    from .album_meta_hidden_headers_item import AlbumMetaHiddenHeadersItem
    from .album_meta_media_resolution_warning_preset import AlbumMetaMediaResolutionWarningPreset
    from .album_with_media import AlbumWithMedia
    from .album_with_media_hidden_headers_item import AlbumWithMediaHiddenHeadersItem
    from .album_with_media_media_resolution_warning_preset import AlbumWithMediaMediaResolutionWarningPreset
    from .auth_state import AuthState
    from .auth_state_state import AuthStateState
    from .complete_part import CompletePart
    from .complete_upload_response import CompleteUploadResponse
    from .create_upload_response import CreateUploadResponse
    from .date_range import DateRange
    from .download_in_progress import DownloadInProgress
    from .error_data import ErrorData
    from .export_done import ExportDone
    from .export_error import ExportError
    from .export_progress import ExportProgress
    from .google_media_id import GoogleMediaId
    from .health_status import HealthStatus
    from .http_validation_error import HttpValidationError
    from .import_completed import ImportCompleted
    from .import_completed_type import ImportCompletedType
    from .import_failed import ImportFailed
    from .import_in_progress import ImportInProgress
    from .local_user import LocalUser
    from .location import Location
    from .match_completed import MatchCompleted
    from .match_in_progress import MatchInProgress
    from .match_result import MatchResult
    from .panorama_config import PanoramaConfig
    from .pdf_busy import PdfBusy
    from .pdf_done import PdfDone
    from .pdf_error import PdfError
    from .pdf_progress import PdfProgress
    from .pdf_progress_phase import PdfProgressPhase
    from .pdf_queued import PdfQueued
    from .pending_upload import PendingUpload
    from .pending_upload_status import PendingUploadStatus
    from .phase_update import PhaseUpdate
    from .picker_session_id import PickerSessionId
    from .picker_session_response import PickerSessionResponse
    from .point import Point
    from .print_bundle import PrintBundle
    from .processing_phase import ProcessingPhase
    from .provider_part import ProviderPart
    from .public_settings import PublicSettings
    from .public_settings_environment import PublicSettingsEnvironment
    from .segment import Segment
    from .segment_kind import SegmentKind
    from .segment_outline import SegmentOutline
    from .segments_found import SegmentsFound
    from .selection_required_event import SelectionRequiredEvent
    from .session_status_response import SessionStatusResponse
    from .sign_part_response import SignPartResponse
    from .sign_part_response_method import SignPartResponseMethod
    from .step_page_kind import StepPageKind
    from .step_page_layout import StepPageLayout
    from .step_read import StepRead
    from .trip_choice import TripChoice
    from .trip_meta import TripMeta
    from .trip_start import TripStart
    from .upgrade_completed import UpgradeCompleted
    from .upgrade_failed import UpgradeFailed
    from .upload_complete_event import UploadCompleteEvent
    from .upload_error_event import UploadErrorEvent
    from .upload_metadata import UploadMetadata
    from .upload_progress_update import UploadProgressUpdate
    from .upload_progress_update_phase import UploadProgressUpdatePhase
    from .upload_result import UploadResult
    from .user_public import UserPublic
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .weather import Weather
    from .weather_data import WeatherData
_dynamic_imports: typing.Dict[str, str] = {
    "AlbumChapter": ".album_chapter",
    "AlbumMedia": ".album_media",
    "AlbumMeta": ".album_meta",
    "AlbumMetaHiddenHeadersItem": ".album_meta_hidden_headers_item",
    "AlbumMetaMediaResolutionWarningPreset": ".album_meta_media_resolution_warning_preset",
    "AlbumWithMedia": ".album_with_media",
    "AlbumWithMediaHiddenHeadersItem": ".album_with_media_hidden_headers_item",
    "AlbumWithMediaMediaResolutionWarningPreset": ".album_with_media_media_resolution_warning_preset",
    "AuthState": ".auth_state",
    "AuthStateState": ".auth_state_state",
    "CompletePart": ".complete_part",
    "CompleteUploadResponse": ".complete_upload_response",
    "CreateUploadResponse": ".create_upload_response",
    "DateRange": ".date_range",
    "DownloadInProgress": ".download_in_progress",
    "ErrorData": ".error_data",
    "ExportDone": ".export_done",
    "ExportError": ".export_error",
    "ExportProgress": ".export_progress",
    "GoogleMediaId": ".google_media_id",
    "HealthStatus": ".health_status",
    "HttpValidationError": ".http_validation_error",
    "ImportCompleted": ".import_completed",
    "ImportCompletedType": ".import_completed_type",
    "ImportFailed": ".import_failed",
    "ImportInProgress": ".import_in_progress",
    "LocalUser": ".local_user",
    "Location": ".location",
    "MatchCompleted": ".match_completed",
    "MatchInProgress": ".match_in_progress",
    "MatchResult": ".match_result",
    "PanoramaConfig": ".panorama_config",
    "PdfBusy": ".pdf_busy",
    "PdfDone": ".pdf_done",
    "PdfError": ".pdf_error",
    "PdfProgress": ".pdf_progress",
    "PdfProgressPhase": ".pdf_progress_phase",
    "PdfQueued": ".pdf_queued",
    "PendingUpload": ".pending_upload",
    "PendingUploadStatus": ".pending_upload_status",
    "PhaseUpdate": ".phase_update",
    "PickerSessionId": ".picker_session_id",
    "PickerSessionResponse": ".picker_session_response",
    "Point": ".point",
    "PrintBundle": ".print_bundle",
    "ProcessingPhase": ".processing_phase",
    "ProviderPart": ".provider_part",
    "PublicSettings": ".public_settings",
    "PublicSettingsEnvironment": ".public_settings_environment",
    "Segment": ".segment",
    "SegmentKind": ".segment_kind",
    "SegmentOutline": ".segment_outline",
    "SegmentsFound": ".segments_found",
    "SelectionRequiredEvent": ".selection_required_event",
    "SessionStatusResponse": ".session_status_response",
    "SignPartResponse": ".sign_part_response",
    "SignPartResponseMethod": ".sign_part_response_method",
    "StepPageKind": ".step_page_kind",
    "StepPageLayout": ".step_page_layout",
    "StepRead": ".step_read",
    "TripChoice": ".trip_choice",
    "TripMeta": ".trip_meta",
    "TripStart": ".trip_start",
    "UpgradeCompleted": ".upgrade_completed",
    "UpgradeFailed": ".upgrade_failed",
    "UploadCompleteEvent": ".upload_complete_event",
    "UploadErrorEvent": ".upload_error_event",
    "UploadMetadata": ".upload_metadata",
    "UploadProgressUpdate": ".upload_progress_update",
    "UploadProgressUpdatePhase": ".upload_progress_update_phase",
    "UploadResult": ".upload_result",
    "UserPublic": ".user_public",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "Weather": ".weather",
    "WeatherData": ".weather_data",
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
    "AlbumChapter",
    "AlbumMedia",
    "AlbumMeta",
    "AlbumMetaHiddenHeadersItem",
    "AlbumMetaMediaResolutionWarningPreset",
    "AlbumWithMedia",
    "AlbumWithMediaHiddenHeadersItem",
    "AlbumWithMediaMediaResolutionWarningPreset",
    "AuthState",
    "AuthStateState",
    "CompletePart",
    "CompleteUploadResponse",
    "CreateUploadResponse",
    "DateRange",
    "DownloadInProgress",
    "ErrorData",
    "ExportDone",
    "ExportError",
    "ExportProgress",
    "GoogleMediaId",
    "HealthStatus",
    "HttpValidationError",
    "ImportCompleted",
    "ImportCompletedType",
    "ImportFailed",
    "ImportInProgress",
    "LocalUser",
    "Location",
    "MatchCompleted",
    "MatchInProgress",
    "MatchResult",
    "PanoramaConfig",
    "PdfBusy",
    "PdfDone",
    "PdfError",
    "PdfProgress",
    "PdfProgressPhase",
    "PdfQueued",
    "PendingUpload",
    "PendingUploadStatus",
    "PhaseUpdate",
    "PickerSessionId",
    "PickerSessionResponse",
    "Point",
    "PrintBundle",
    "ProcessingPhase",
    "ProviderPart",
    "PublicSettings",
    "PublicSettingsEnvironment",
    "Segment",
    "SegmentKind",
    "SegmentOutline",
    "SegmentsFound",
    "SelectionRequiredEvent",
    "SessionStatusResponse",
    "SignPartResponse",
    "SignPartResponseMethod",
    "StepPageKind",
    "StepPageLayout",
    "StepRead",
    "TripChoice",
    "TripMeta",
    "TripStart",
    "UpgradeCompleted",
    "UpgradeFailed",
    "UploadCompleteEvent",
    "UploadErrorEvent",
    "UploadMetadata",
    "UploadProgressUpdate",
    "UploadProgressUpdatePhase",
    "UploadResult",
    "UserPublic",
    "ValidationError",
    "ValidationErrorLocItem",
    "Weather",
    "WeatherData",
]
