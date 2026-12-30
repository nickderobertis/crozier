

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoPipelineViperThumbnailerColumnDataRerunStatus(enum.StrEnum):
    """
    Analysis result of running the rerun thumbnailer
    """

    RERUN_FAILED = "RERUN_FAILED"
    RERUN_NO_ACTION_CUSTOM_THUMB = "RERUN_NO_ACTION_CUSTOM_THUMB"
    RERUN_NO_ACTION_ALREADY_EXISTS = "RERUN_NO_ACTION_ALREADY_EXISTS"
    RERUN_NO_ACTION_RECOMPUTE_DISABLED = "RERUN_NO_ACTION_RECOMPUTE_DISABLED"
    RERUN_NO_ACTION_DEFAULT_THUMBNAILS_MISSING = "RERUN_NO_ACTION_DEFAULT_THUMBNAILS_MISSING"
    RERUN_NO_ACTION_DEFAULT_THUMBNAILS_TIMESTAMP_MISSING = "RERUN_NO_ACTION_DEFAULT_THUMBNAILS_TIMESTAMP_MISSING"
    RERUN_NO_ACTION_THUMBNAIL_SERVICE_FAILURE = "RERUN_NO_ACTION_THUMBNAIL_SERVICE_FAILURE"
    RERUN_NO_ACTION_UNUSUAL_THUMBNAIL_DATA = "RERUN_NO_ACTION_UNUSUAL_THUMBNAIL_DATA"
    RERUN_PERFORM_EXTRACTION = "RERUN_PERFORM_EXTRACTION"

    def visit(
        self,
        rerun_failed: typing.Callable[[], T_Result],
        rerun_no_action_custom_thumb: typing.Callable[[], T_Result],
        rerun_no_action_already_exists: typing.Callable[[], T_Result],
        rerun_no_action_recompute_disabled: typing.Callable[[], T_Result],
        rerun_no_action_default_thumbnails_missing: typing.Callable[[], T_Result],
        rerun_no_action_default_thumbnails_timestamp_missing: typing.Callable[[], T_Result],
        rerun_no_action_thumbnail_service_failure: typing.Callable[[], T_Result],
        rerun_no_action_unusual_thumbnail_data: typing.Callable[[], T_Result],
        rerun_perform_extraction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_FAILED:
            return rerun_failed()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_CUSTOM_THUMB:
            return rerun_no_action_custom_thumb()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_ALREADY_EXISTS:
            return rerun_no_action_already_exists()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_RECOMPUTE_DISABLED:
            return rerun_no_action_recompute_disabled()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_DEFAULT_THUMBNAILS_MISSING:
            return rerun_no_action_default_thumbnails_missing()
        if (
            self
            is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_DEFAULT_THUMBNAILS_TIMESTAMP_MISSING
        ):
            return rerun_no_action_default_thumbnails_timestamp_missing()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_THUMBNAIL_SERVICE_FAILURE:
            return rerun_no_action_thumbnail_service_failure()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_NO_ACTION_UNUSUAL_THUMBNAIL_DATA:
            return rerun_no_action_unusual_thumbnail_data()
        if self is VideoPipelineViperThumbnailerColumnDataRerunStatus.RERUN_PERFORM_EXTRACTION:
            return rerun_perform_extraction()
