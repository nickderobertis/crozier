



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .audio_props import AudioProps
    from .audio_video import AudioVideo
    from .audio_video_media_info import AudioVideoMediaInfo, AudioVideoMediaInfo_Audio, AudioVideoMediaInfo_Video
    from .auto_clips_complete_event_payload import AutoClipsCompleteEventPayload
    from .auto_clips_complete_event_payload_body import AutoClipsCompleteEventPayloadBody
    from .auto_clips_complete_event_payload_event import AutoClipsCompleteEventPayloadEvent
    from .auto_clips_error_payload import AutoClipsErrorPayload
    from .auto_clips_error_payload_body import AutoClipsErrorPayloadBody
    from .auto_clips_error_payload_event import AutoClipsErrorPayloadEvent
    from .auto_clips_new_clips_event_payload import AutoClipsNewClipsEventPayload
    from .auto_clips_new_clips_event_payload_body import AutoClipsNewClipsEventPayloadBody
    from .auto_clips_new_clips_event_payload_event import AutoClipsNewClipsEventPayloadEvent
    from .clip import Clip
    from .clip_params import ClipParams
    from .clip_webhook import ClipWebhook
    from .clip_webhook_events_item import ClipWebhookEventsItem
    from .complete_status import CompleteStatus
    from .complete_status_status import CompleteStatusStatus
    from .error_payload import ErrorPayload
    from .error_status import ErrorStatus
    from .error_status_status import ErrorStatusStatus
    from .image_props import ImageProps
    from .import_media_complete_payload import ImportMediaCompletePayload
    from .import_media_complete_payload_body import ImportMediaCompletePayloadBody
    from .import_media_complete_payload_body_status import ImportMediaCompletePayloadBodyStatus
    from .import_media_complete_payload_event import ImportMediaCompletePayloadEvent
    from .import_media_error_payload import ImportMediaErrorPayload
    from .import_media_error_payload_body import ImportMediaErrorPayloadBody
    from .import_media_error_payload_event import ImportMediaErrorPayloadEvent
    from .media import Media
    from .media_base import MediaBase
    from .media_media_info import MediaMediaInfo, MediaMediaInfo_Audio, MediaMediaInfo_Image, MediaMediaInfo_Video
    from .media_types import MediaTypes
    from .processing_status import ProcessingStatus
    from .processing_status_status import ProcessingStatusStatus
    from .render_id import RenderId
    from .render_video import RenderVideo
    from .render_video_clip_complete_payload import RenderVideoClipCompletePayload
    from .render_video_clip_complete_payload_body import RenderVideoClipCompletePayloadBody
    from .render_video_clip_complete_payload_body_status import RenderVideoClipCompletePayloadBodyStatus
    from .render_video_clip_complete_payload_event import RenderVideoClipCompletePayloadEvent
    from .render_video_clip_error_payload import RenderVideoClipErrorPayload
    from .render_video_clip_error_payload_body import RenderVideoClipErrorPayloadBody
    from .render_video_clip_error_payload_event import RenderVideoClipErrorPayloadEvent
    from .render_video_clip_response import RenderVideoClipResponse
    from .render_video_crop import RenderVideoCrop
    from .render_video_crop_aspect_ratio import RenderVideoCropAspectRatio
    from .run_id import RunId
    from .source_media_url import SourceMediaUrl
    from .status import Status
    from .video import Video
    from .video_props import VideoProps
    from .video_props_type import VideoPropsType
    from .webhook import Webhook
    from .webhook_events_item import WebhookEventsItem
_dynamic_imports: typing.Dict[str, str] = {
    "AudioProps": ".audio_props",
    "AudioVideo": ".audio_video",
    "AudioVideoMediaInfo": ".audio_video_media_info",
    "AudioVideoMediaInfo_Audio": ".audio_video_media_info",
    "AudioVideoMediaInfo_Video": ".audio_video_media_info",
    "AutoClipsCompleteEventPayload": ".auto_clips_complete_event_payload",
    "AutoClipsCompleteEventPayloadBody": ".auto_clips_complete_event_payload_body",
    "AutoClipsCompleteEventPayloadEvent": ".auto_clips_complete_event_payload_event",
    "AutoClipsErrorPayload": ".auto_clips_error_payload",
    "AutoClipsErrorPayloadBody": ".auto_clips_error_payload_body",
    "AutoClipsErrorPayloadEvent": ".auto_clips_error_payload_event",
    "AutoClipsNewClipsEventPayload": ".auto_clips_new_clips_event_payload",
    "AutoClipsNewClipsEventPayloadBody": ".auto_clips_new_clips_event_payload_body",
    "AutoClipsNewClipsEventPayloadEvent": ".auto_clips_new_clips_event_payload_event",
    "Clip": ".clip",
    "ClipParams": ".clip_params",
    "ClipWebhook": ".clip_webhook",
    "ClipWebhookEventsItem": ".clip_webhook_events_item",
    "CompleteStatus": ".complete_status",
    "CompleteStatusStatus": ".complete_status_status",
    "ErrorPayload": ".error_payload",
    "ErrorStatus": ".error_status",
    "ErrorStatusStatus": ".error_status_status",
    "ImageProps": ".image_props",
    "ImportMediaCompletePayload": ".import_media_complete_payload",
    "ImportMediaCompletePayloadBody": ".import_media_complete_payload_body",
    "ImportMediaCompletePayloadBodyStatus": ".import_media_complete_payload_body_status",
    "ImportMediaCompletePayloadEvent": ".import_media_complete_payload_event",
    "ImportMediaErrorPayload": ".import_media_error_payload",
    "ImportMediaErrorPayloadBody": ".import_media_error_payload_body",
    "ImportMediaErrorPayloadEvent": ".import_media_error_payload_event",
    "Media": ".media",
    "MediaBase": ".media_base",
    "MediaMediaInfo": ".media_media_info",
    "MediaMediaInfo_Audio": ".media_media_info",
    "MediaMediaInfo_Image": ".media_media_info",
    "MediaMediaInfo_Video": ".media_media_info",
    "MediaTypes": ".media_types",
    "ProcessingStatus": ".processing_status",
    "ProcessingStatusStatus": ".processing_status_status",
    "RenderId": ".render_id",
    "RenderVideo": ".render_video",
    "RenderVideoClipCompletePayload": ".render_video_clip_complete_payload",
    "RenderVideoClipCompletePayloadBody": ".render_video_clip_complete_payload_body",
    "RenderVideoClipCompletePayloadBodyStatus": ".render_video_clip_complete_payload_body_status",
    "RenderVideoClipCompletePayloadEvent": ".render_video_clip_complete_payload_event",
    "RenderVideoClipErrorPayload": ".render_video_clip_error_payload",
    "RenderVideoClipErrorPayloadBody": ".render_video_clip_error_payload_body",
    "RenderVideoClipErrorPayloadEvent": ".render_video_clip_error_payload_event",
    "RenderVideoClipResponse": ".render_video_clip_response",
    "RenderVideoCrop": ".render_video_crop",
    "RenderVideoCropAspectRatio": ".render_video_crop_aspect_ratio",
    "RunId": ".run_id",
    "SourceMediaUrl": ".source_media_url",
    "Status": ".status",
    "Video": ".video",
    "VideoProps": ".video_props",
    "VideoPropsType": ".video_props_type",
    "Webhook": ".webhook",
    "WebhookEventsItem": ".webhook_events_item",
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
    "AudioProps",
    "AudioVideo",
    "AudioVideoMediaInfo",
    "AudioVideoMediaInfo_Audio",
    "AudioVideoMediaInfo_Video",
    "AutoClipsCompleteEventPayload",
    "AutoClipsCompleteEventPayloadBody",
    "AutoClipsCompleteEventPayloadEvent",
    "AutoClipsErrorPayload",
    "AutoClipsErrorPayloadBody",
    "AutoClipsErrorPayloadEvent",
    "AutoClipsNewClipsEventPayload",
    "AutoClipsNewClipsEventPayloadBody",
    "AutoClipsNewClipsEventPayloadEvent",
    "Clip",
    "ClipParams",
    "ClipWebhook",
    "ClipWebhookEventsItem",
    "CompleteStatus",
    "CompleteStatusStatus",
    "ErrorPayload",
    "ErrorStatus",
    "ErrorStatusStatus",
    "ImageProps",
    "ImportMediaCompletePayload",
    "ImportMediaCompletePayloadBody",
    "ImportMediaCompletePayloadBodyStatus",
    "ImportMediaCompletePayloadEvent",
    "ImportMediaErrorPayload",
    "ImportMediaErrorPayloadBody",
    "ImportMediaErrorPayloadEvent",
    "Media",
    "MediaBase",
    "MediaMediaInfo",
    "MediaMediaInfo_Audio",
    "MediaMediaInfo_Image",
    "MediaMediaInfo_Video",
    "MediaTypes",
    "ProcessingStatus",
    "ProcessingStatusStatus",
    "RenderId",
    "RenderVideo",
    "RenderVideoClipCompletePayload",
    "RenderVideoClipCompletePayloadBody",
    "RenderVideoClipCompletePayloadBodyStatus",
    "RenderVideoClipCompletePayloadEvent",
    "RenderVideoClipErrorPayload",
    "RenderVideoClipErrorPayloadBody",
    "RenderVideoClipErrorPayloadEvent",
    "RenderVideoClipResponse",
    "RenderVideoCrop",
    "RenderVideoCropAspectRatio",
    "RunId",
    "SourceMediaUrl",
    "Status",
    "Video",
    "VideoProps",
    "VideoPropsType",
    "Webhook",
    "WebhookEventsItem",
]
