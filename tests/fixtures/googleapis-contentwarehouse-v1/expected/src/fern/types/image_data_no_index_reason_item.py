

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageDataNoIndexReasonItem(enum.StrEnum):
    NO_INDEX_IMAGE_URL_NOT_SELECTED = "NO_INDEX_IMAGE_URL_NOT_SELECTED"
    NO_INDEX_REFERRER_URL_NOT_SELECTED = "NO_INDEX_REFERRER_URL_NOT_SELECTED"
    NO_INDEX_X_RAW_IMAGE = "NO_INDEX_X_RAW_IMAGE"
    NO_INDEX_FAVICON = "NO_INDEX_FAVICON"
    NO_INDEX_DETECTED_VIA_CONTENT = "NO_INDEX_DETECTED_VIA_CONTENT"
    NO_INDEX_EXTERNAL_VIDEO_THUMBNAIL = "NO_INDEX_EXTERNAL_VIDEO_THUMBNAIL"
    NO_INDEX_ONSITE_ANCHOR = "NO_INDEX_ONSITE_ANCHOR"
    NO_INDEX_RSS_FEED = "NO_INDEX_RSS_FEED"
    NO_INDEX_REJECTED_BY_IMAGE_SELECTION = "NO_INDEX_REJECTED_BY_IMAGE_SELECTION"
    NO_INDEX_EXPIRED_THUMBNAIL = "NO_INDEX_EXPIRED_THUMBNAIL"
    NO_INDEX_REJECTED_BY_IMAGE_SELECTION_V1 = "NO_INDEX_REJECTED_BY_IMAGE_SELECTION_V1"
    NO_INDEX_REJECTED_BY_PYTHIA = "NO_INDEX_REJECTED_BY_PYTHIA"
    NO_INDEX_EMPTY_THUMBNAIL = "NO_INDEX_EMPTY_THUMBNAIL"

    def visit(
        self,
        no_index_image_url_not_selected: typing.Callable[[], T_Result],
        no_index_referrer_url_not_selected: typing.Callable[[], T_Result],
        no_index_x_raw_image: typing.Callable[[], T_Result],
        no_index_favicon: typing.Callable[[], T_Result],
        no_index_detected_via_content: typing.Callable[[], T_Result],
        no_index_external_video_thumbnail: typing.Callable[[], T_Result],
        no_index_onsite_anchor: typing.Callable[[], T_Result],
        no_index_rss_feed: typing.Callable[[], T_Result],
        no_index_rejected_by_image_selection: typing.Callable[[], T_Result],
        no_index_expired_thumbnail: typing.Callable[[], T_Result],
        no_index_rejected_by_image_selection_v1: typing.Callable[[], T_Result],
        no_index_rejected_by_pythia: typing.Callable[[], T_Result],
        no_index_empty_thumbnail: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageDataNoIndexReasonItem.NO_INDEX_IMAGE_URL_NOT_SELECTED:
            return no_index_image_url_not_selected()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_REFERRER_URL_NOT_SELECTED:
            return no_index_referrer_url_not_selected()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_X_RAW_IMAGE:
            return no_index_x_raw_image()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_FAVICON:
            return no_index_favicon()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_DETECTED_VIA_CONTENT:
            return no_index_detected_via_content()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_EXTERNAL_VIDEO_THUMBNAIL:
            return no_index_external_video_thumbnail()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_ONSITE_ANCHOR:
            return no_index_onsite_anchor()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_RSS_FEED:
            return no_index_rss_feed()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_REJECTED_BY_IMAGE_SELECTION:
            return no_index_rejected_by_image_selection()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_EXPIRED_THUMBNAIL:
            return no_index_expired_thumbnail()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_REJECTED_BY_IMAGE_SELECTION_V1:
            return no_index_rejected_by_image_selection_v1()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_REJECTED_BY_PYTHIA:
            return no_index_rejected_by_pythia()
        if self is ImageDataNoIndexReasonItem.NO_INDEX_EMPTY_THUMBNAIL:
            return no_index_empty_thumbnail()
