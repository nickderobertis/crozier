

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifIptcMetadataModelReleaseStatus(enum.StrEnum):
    MR_UNKNOWN = "MR_UNKNOWN"
    MR_NONE = "MR_NONE"
    MR_NOT_APPLICABLE = "MR_NOT_APPLICABLE"
    MR_UNLIMITED = "MR_UNLIMITED"
    MR_LIMITED_OR_INCOMPLETE = "MR_LIMITED_OR_INCOMPLETE"

    def visit(
        self,
        mr_unknown: typing.Callable[[], T_Result],
        mr_none: typing.Callable[[], T_Result],
        mr_not_applicable: typing.Callable[[], T_Result],
        mr_unlimited: typing.Callable[[], T_Result],
        mr_limited_or_incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageExifIptcMetadataModelReleaseStatus.MR_UNKNOWN:
            return mr_unknown()
        if self is ImageExifIptcMetadataModelReleaseStatus.MR_NONE:
            return mr_none()
        if self is ImageExifIptcMetadataModelReleaseStatus.MR_NOT_APPLICABLE:
            return mr_not_applicable()
        if self is ImageExifIptcMetadataModelReleaseStatus.MR_UNLIMITED:
            return mr_unlimited()
        if self is ImageExifIptcMetadataModelReleaseStatus.MR_LIMITED_OR_INCOMPLETE:
            return mr_limited_or_incomplete()
