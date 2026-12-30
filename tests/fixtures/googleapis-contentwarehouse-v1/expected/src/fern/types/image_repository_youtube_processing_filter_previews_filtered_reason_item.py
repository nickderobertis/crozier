

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    CONTENT_CLAIMS = "CONTENT_CLAIMS"
    MATURE_CONTENT = "MATURE_CONTENT"
    INVALID_VIDEO_DATA = "INVALID_VIDEO_DATA"
    NO_VSI = "NO_VSI"
    SHORT_DURATION = "SHORT_DURATION"
    NO_DURATION = "NO_DURATION"
    EMPTY_DATA = "EMPTY_DATA"
    DELETED = "DELETED"
    OFFICIAL_MUSIC_VIDEO = "OFFICIAL_MUSIC_VIDEO"
    PREMIUM_CONTENT = "PREMIUM_CONTENT"
    ART_TRACK = "ART_TRACK"
    PHARMA_CHANNEL = "PHARMA_CHANNEL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        content_claims: typing.Callable[[], T_Result],
        mature_content: typing.Callable[[], T_Result],
        invalid_video_data: typing.Callable[[], T_Result],
        no_vsi: typing.Callable[[], T_Result],
        short_duration: typing.Callable[[], T_Result],
        no_duration: typing.Callable[[], T_Result],
        empty_data: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        official_music_video: typing.Callable[[], T_Result],
        premium_content: typing.Callable[[], T_Result],
        art_track: typing.Callable[[], T_Result],
        pharma_channel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.UNKNOWN:
            return unknown()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.CONTENT_CLAIMS:
            return content_claims()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.MATURE_CONTENT:
            return mature_content()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.INVALID_VIDEO_DATA:
            return invalid_video_data()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.NO_VSI:
            return no_vsi()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.SHORT_DURATION:
            return short_duration()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.NO_DURATION:
            return no_duration()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.EMPTY_DATA:
            return empty_data()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.DELETED:
            return deleted()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.OFFICIAL_MUSIC_VIDEO:
            return official_music_video()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.PREMIUM_CONTENT:
            return premium_content()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.ART_TRACK:
            return art_track()
        if self is ImageRepositoryYoutubeProcessingFilterPreviewsFilteredReasonItem.PHARMA_CHANNEL:
            return pharma_channel()
