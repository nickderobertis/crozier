

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchVideoAnchorsFilterReasonItem(enum.StrEnum):
    UNKNOWN_REASON = "UNKNOWN_REASON"
    DISPLAY_SIZE_LIMIT = "DISPLAY_SIZE_LIMIT"
    THUMBNAIL_MISSING = "THUMBNAIL_MISSING"
    THUMBNAIL_UNSAFE = "THUMBNAIL_UNSAFE"
    LABEL_UNSAFE = "LABEL_UNSAFE"
    TITLE_DUPLICATE_AND_CLOSE_TO_START = "TITLE_DUPLICATE_AND_CLOSE_TO_START"
    POLICY = "POLICY"
    INVALID_TIMESTAMP = "INVALID_TIMESTAMP"
    NO_ANCHOR_DESTINATION_URL = "NO_ANCHOR_DESTINATION_URL"
    LABEL_WITH_RESTRICTED_ENTITIES = "LABEL_WITH_RESTRICTED_ENTITIES"
    LABEL_WITH_PERSON_NAMES = "LABEL_WITH_PERSON_NAMES"
    LABEL_IN_VIDEO_WITH_RESTRICTED_PETACATS = "LABEL_IN_VIDEO_WITH_RESTRICTED_PETACATS"
    LABEL_REMOVED_BY_GENERAL_SAFE_SEARCH = "LABEL_REMOVED_BY_GENERAL_SAFE_SEARCH"
    LABEL_REMOVED_BY_FRINGE_SAFE_SEARCH = "LABEL_REMOVED_BY_FRINGE_SAFE_SEARCH"
    LABEL_REMOVED_BY_OFFENSIVE_SAFE_SEARCH = "LABEL_REMOVED_BY_OFFENSIVE_SAFE_SEARCH"
    LABEL_IN_VIDEO_GENERAL_SAFE_SEARCH = "LABEL_IN_VIDEO_GENERAL_SAFE_SEARCH"

    def visit(
        self,
        unknown_reason: typing.Callable[[], T_Result],
        display_size_limit: typing.Callable[[], T_Result],
        thumbnail_missing: typing.Callable[[], T_Result],
        thumbnail_unsafe: typing.Callable[[], T_Result],
        label_unsafe: typing.Callable[[], T_Result],
        title_duplicate_and_close_to_start: typing.Callable[[], T_Result],
        policy: typing.Callable[[], T_Result],
        invalid_timestamp: typing.Callable[[], T_Result],
        no_anchor_destination_url: typing.Callable[[], T_Result],
        label_with_restricted_entities: typing.Callable[[], T_Result],
        label_with_person_names: typing.Callable[[], T_Result],
        label_in_video_with_restricted_petacats: typing.Callable[[], T_Result],
        label_removed_by_general_safe_search: typing.Callable[[], T_Result],
        label_removed_by_fringe_safe_search: typing.Callable[[], T_Result],
        label_removed_by_offensive_safe_search: typing.Callable[[], T_Result],
        label_in_video_general_safe_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.UNKNOWN_REASON:
            return unknown_reason()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.DISPLAY_SIZE_LIMIT:
            return display_size_limit()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.THUMBNAIL_MISSING:
            return thumbnail_missing()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.THUMBNAIL_UNSAFE:
            return thumbnail_unsafe()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_UNSAFE:
            return label_unsafe()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.TITLE_DUPLICATE_AND_CLOSE_TO_START:
            return title_duplicate_and_close_to_start()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.POLICY:
            return policy()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.INVALID_TIMESTAMP:
            return invalid_timestamp()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.NO_ANCHOR_DESTINATION_URL:
            return no_anchor_destination_url()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_WITH_RESTRICTED_ENTITIES:
            return label_with_restricted_entities()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_WITH_PERSON_NAMES:
            return label_with_person_names()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_IN_VIDEO_WITH_RESTRICTED_PETACATS:
            return label_in_video_with_restricted_petacats()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_REMOVED_BY_GENERAL_SAFE_SEARCH:
            return label_removed_by_general_safe_search()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_REMOVED_BY_FRINGE_SAFE_SEARCH:
            return label_removed_by_fringe_safe_search()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_REMOVED_BY_OFFENSIVE_SAFE_SEARCH:
            return label_removed_by_offensive_safe_search()
        if self is VideoContentSearchVideoAnchorsFilterReasonItem.LABEL_IN_VIDEO_GENERAL_SAFE_SEARCH:
            return label_in_video_general_safe_search()
