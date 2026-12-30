

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifImageEmbeddedMetadataGpsStatus(enum.StrEnum):
    GPS_STATUS_ACTIVE = "GPS_STATUS_ACTIVE"
    GPS_STATUS_VOID = "GPS_STATUS_VOID"

    def visit(
        self, gps_status_active: typing.Callable[[], T_Result], gps_status_void: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ImageExifImageEmbeddedMetadataGpsStatus.GPS_STATUS_ACTIVE:
            return gps_status_active()
        if self is ImageExifImageEmbeddedMetadataGpsStatus.GPS_STATUS_VOID:
            return gps_status_void()
