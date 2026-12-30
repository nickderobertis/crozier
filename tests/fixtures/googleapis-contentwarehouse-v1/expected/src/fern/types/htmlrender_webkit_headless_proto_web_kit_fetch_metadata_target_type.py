

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType(enum.StrEnum):
    TARGET_UNSPECIFIED = "TARGET_UNSPECIFIED"
    TARGET_MAIN_FRAME = "TARGET_MAIN_FRAME"
    TARGET_SUBFRAME = "TARGET_SUBFRAME"
    TARGET_SUBRESOURCE = "TARGET_SUBRESOURCE"
    TARGET_STYLE_SHEET = "TARGET_STYLE_SHEET"
    TARGET_SCRIPT = "TARGET_SCRIPT"
    TARGET_FONT = "TARGET_FONT"
    TARGET_IMAGE = "TARGET_IMAGE"
    TARGET_OBJECT = "TARGET_OBJECT"
    TARGET_MEDIA = "TARGET_MEDIA"
    TARGET_WORKER = "TARGET_WORKER"
    TARGET_SHARED_WORKER = "TARGET_SHARED_WORKER"
    TARGET_PREFETCH = "TARGET_PREFETCH"
    TARGET_FAVICON = "TARGET_FAVICON"
    TARGET_XHR = "TARGET_XHR"
    TARGET_TEXT_TRACK = "TARGET_TEXT_TRACK"
    TARGET_BEACON = "TARGET_BEACON"
    TARGET_FILE = "TARGET_FILE"
    TARGET_MANIFEST = "TARGET_MANIFEST"
    TARGET_PING = "TARGET_PING"
    TARGET_RAW = "TARGET_RAW"
    TARGET_EVENT_SOURCE = "TARGET_EVENT_SOURCE"

    def visit(
        self,
        target_unspecified: typing.Callable[[], T_Result],
        target_main_frame: typing.Callable[[], T_Result],
        target_subframe: typing.Callable[[], T_Result],
        target_subresource: typing.Callable[[], T_Result],
        target_style_sheet: typing.Callable[[], T_Result],
        target_script: typing.Callable[[], T_Result],
        target_font: typing.Callable[[], T_Result],
        target_image: typing.Callable[[], T_Result],
        target_object: typing.Callable[[], T_Result],
        target_media: typing.Callable[[], T_Result],
        target_worker: typing.Callable[[], T_Result],
        target_shared_worker: typing.Callable[[], T_Result],
        target_prefetch: typing.Callable[[], T_Result],
        target_favicon: typing.Callable[[], T_Result],
        target_xhr: typing.Callable[[], T_Result],
        target_text_track: typing.Callable[[], T_Result],
        target_beacon: typing.Callable[[], T_Result],
        target_file: typing.Callable[[], T_Result],
        target_manifest: typing.Callable[[], T_Result],
        target_ping: typing.Callable[[], T_Result],
        target_raw: typing.Callable[[], T_Result],
        target_event_source: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_UNSPECIFIED:
            return target_unspecified()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_MAIN_FRAME:
            return target_main_frame()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_SUBFRAME:
            return target_subframe()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_SUBRESOURCE:
            return target_subresource()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_STYLE_SHEET:
            return target_style_sheet()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_SCRIPT:
            return target_script()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_FONT:
            return target_font()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_IMAGE:
            return target_image()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_OBJECT:
            return target_object()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_MEDIA:
            return target_media()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_WORKER:
            return target_worker()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_SHARED_WORKER:
            return target_shared_worker()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_PREFETCH:
            return target_prefetch()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_FAVICON:
            return target_favicon()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_XHR:
            return target_xhr()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_TEXT_TRACK:
            return target_text_track()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_BEACON:
            return target_beacon()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_FILE:
            return target_file()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_MANIFEST:
            return target_manifest()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_PING:
            return target_ping()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_RAW:
            return target_raw()
        if self is HtmlrenderWebkitHeadlessProtoWebKitFetchMetadataTargetType.TARGET_EVENT_SOURCE:
            return target_event_source()
