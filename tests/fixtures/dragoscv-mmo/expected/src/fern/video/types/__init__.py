



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .video_audio_tracks_extract_response import VideoAudioTracksExtractResponse
    from .video_audio_tracks_extract_response_tracks_item import VideoAudioTracksExtractResponseTracksItem
    from .video_chapters_response import VideoChaptersResponse
    from .video_chapters_response_chapters_item import VideoChaptersResponseChaptersItem
    from .video_credits_detect_response import VideoCreditsDetectResponse
    from .video_crop_detect_response import VideoCropDetectResponse
    from .video_intro_detect_request_engine import VideoIntroDetectRequestEngine
    from .video_intro_fingerprint_response import VideoIntroFingerprintResponse
    from .video_intro_match_response import VideoIntroMatchResponse
    from .video_intro_match_response_match import VideoIntroMatchResponseMatch
    from .video_lookup_response import VideoLookupResponse
    from .video_loudness_response import VideoLoudnessResponse
    from .video_pre_remux_cancel_response import VideoPreRemuxCancelResponse
    from .video_pre_remux_enqueue_response import VideoPreRemuxEnqueueResponse
    from .video_pre_remux_jobs_response import VideoPreRemuxJobsResponse
    from .video_pre_remux_status_response import VideoPreRemuxStatusResponse
    from .video_probe_response import VideoProbeResponse
    from .video_stream_pause_response import VideoStreamPauseResponse
    from .video_stream_playlist_request_mode import VideoStreamPlaylistRequestMode
    from .video_stream_playlist_request_q import VideoStreamPlaylistRequestQ
    from .video_subs_download_request_provider import VideoSubsDownloadRequestProvider
    from .video_subs_search_request_kind import VideoSubsSearchRequestKind
    from .video_subs_search_response import VideoSubsSearchResponse
_dynamic_imports: typing.Dict[str, str] = {
    "VideoAudioTracksExtractResponse": ".video_audio_tracks_extract_response",
    "VideoAudioTracksExtractResponseTracksItem": ".video_audio_tracks_extract_response_tracks_item",
    "VideoChaptersResponse": ".video_chapters_response",
    "VideoChaptersResponseChaptersItem": ".video_chapters_response_chapters_item",
    "VideoCreditsDetectResponse": ".video_credits_detect_response",
    "VideoCropDetectResponse": ".video_crop_detect_response",
    "VideoIntroDetectRequestEngine": ".video_intro_detect_request_engine",
    "VideoIntroFingerprintResponse": ".video_intro_fingerprint_response",
    "VideoIntroMatchResponse": ".video_intro_match_response",
    "VideoIntroMatchResponseMatch": ".video_intro_match_response_match",
    "VideoLookupResponse": ".video_lookup_response",
    "VideoLoudnessResponse": ".video_loudness_response",
    "VideoPreRemuxCancelResponse": ".video_pre_remux_cancel_response",
    "VideoPreRemuxEnqueueResponse": ".video_pre_remux_enqueue_response",
    "VideoPreRemuxJobsResponse": ".video_pre_remux_jobs_response",
    "VideoPreRemuxStatusResponse": ".video_pre_remux_status_response",
    "VideoProbeResponse": ".video_probe_response",
    "VideoStreamPauseResponse": ".video_stream_pause_response",
    "VideoStreamPlaylistRequestMode": ".video_stream_playlist_request_mode",
    "VideoStreamPlaylistRequestQ": ".video_stream_playlist_request_q",
    "VideoSubsDownloadRequestProvider": ".video_subs_download_request_provider",
    "VideoSubsSearchRequestKind": ".video_subs_search_request_kind",
    "VideoSubsSearchResponse": ".video_subs_search_response",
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
    "VideoAudioTracksExtractResponse",
    "VideoAudioTracksExtractResponseTracksItem",
    "VideoChaptersResponse",
    "VideoChaptersResponseChaptersItem",
    "VideoCreditsDetectResponse",
    "VideoCropDetectResponse",
    "VideoIntroDetectRequestEngine",
    "VideoIntroFingerprintResponse",
    "VideoIntroMatchResponse",
    "VideoIntroMatchResponseMatch",
    "VideoLookupResponse",
    "VideoLoudnessResponse",
    "VideoPreRemuxCancelResponse",
    "VideoPreRemuxEnqueueResponse",
    "VideoPreRemuxJobsResponse",
    "VideoPreRemuxStatusResponse",
    "VideoProbeResponse",
    "VideoStreamPauseResponse",
    "VideoStreamPlaylistRequestMode",
    "VideoStreamPlaylistRequestQ",
    "VideoSubsDownloadRequestProvider",
    "VideoSubsSearchRequestKind",
    "VideoSubsSearchResponse",
]
