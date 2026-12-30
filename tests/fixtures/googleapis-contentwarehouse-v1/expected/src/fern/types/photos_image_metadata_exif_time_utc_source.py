

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PhotosImageMetadataExifTimeUtcSource(enum.StrEnum):
    """
    The exif_time_utc_source indicates the source from which the exif_time_utc field is calculated.
    """

    EXIF_TIME_SOURCE_UNKNOWN = "EXIF_TIME_SOURCE_UNKNOWN"
    GPS_DATE_TIME_STAMP = "GPS_DATE_TIME_STAMP"

    def visit(
        self,
        exif_time_source_unknown: typing.Callable[[], T_Result],
        gps_date_time_stamp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PhotosImageMetadataExifTimeUtcSource.EXIF_TIME_SOURCE_UNKNOWN:
            return exif_time_source_unknown()
        if self is PhotosImageMetadataExifTimeUtcSource.GPS_DATE_TIME_STAMP:
            return gps_date_time_stamp()
