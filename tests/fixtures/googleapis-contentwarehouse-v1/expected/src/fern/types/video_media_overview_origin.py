

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewOrigin(enum.StrEnum):
    ORIGIN_UNKNOWN = "ORIGIN_UNKNOWN"
    ORIGIN_CLIENT = "ORIGIN_CLIENT"
    ORIGIN_UPLOAD = "ORIGIN_UPLOAD"
    ORIGIN_PROCESSING = "ORIGIN_PROCESSING"

    def visit(
        self,
        origin_unknown: typing.Callable[[], T_Result],
        origin_client: typing.Callable[[], T_Result],
        origin_upload: typing.Callable[[], T_Result],
        origin_processing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewOrigin.ORIGIN_UNKNOWN:
            return origin_unknown()
        if self is VideoMediaOverviewOrigin.ORIGIN_CLIENT:
            return origin_client()
        if self is VideoMediaOverviewOrigin.ORIGIN_UPLOAD:
            return origin_upload()
        if self is VideoMediaOverviewOrigin.ORIGIN_PROCESSING:
            return origin_processing()
