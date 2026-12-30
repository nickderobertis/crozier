

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoThumbnailsThumbnailScoreOverwriteReason(enum.StrEnum):
    REASON_NO_OVERWRITE = "REASON_NO_OVERWRITE"
    REASON_UNKNOWN = "REASON_UNKNOWN"
    REASON_RACY_WARTCHPAGE_RATING = "REASON_RACY_WARTCHPAGE_RATING"
    REASON_RACY_THUMBNAIL_RATING = "REASON_RACY_THUMBNAIL_RATING"
    REASON_THUMBNAIL_REPORT = "REASON_THUMBNAIL_REPORT"
    REASON_VIDEO_REPORT = "REASON_VIDEO_REPORT"
    REASON_CLUSTER_HEURISTIC = "REASON_CLUSTER_HEURISTIC"

    def visit(
        self,
        reason_no_overwrite: typing.Callable[[], T_Result],
        reason_unknown: typing.Callable[[], T_Result],
        reason_racy_wartchpage_rating: typing.Callable[[], T_Result],
        reason_racy_thumbnail_rating: typing.Callable[[], T_Result],
        reason_thumbnail_report: typing.Callable[[], T_Result],
        reason_video_report: typing.Callable[[], T_Result],
        reason_cluster_heuristic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_NO_OVERWRITE:
            return reason_no_overwrite()
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_UNKNOWN:
            return reason_unknown()
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_RACY_WARTCHPAGE_RATING:
            return reason_racy_wartchpage_rating()
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_RACY_THUMBNAIL_RATING:
            return reason_racy_thumbnail_rating()
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_THUMBNAIL_REPORT:
            return reason_thumbnail_report()
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_VIDEO_REPORT:
            return reason_video_report()
        if self is VideoThumbnailsThumbnailScoreOverwriteReason.REASON_CLUSTER_HEURISTIC:
            return reason_cluster_heuristic()
