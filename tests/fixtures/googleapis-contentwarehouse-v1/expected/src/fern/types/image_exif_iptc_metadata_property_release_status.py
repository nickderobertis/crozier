

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifIptcMetadataPropertyReleaseStatus(enum.StrEnum):
    PR_UNKNOWN = "PR_UNKNOWN"
    PR_NONE = "PR_NONE"
    PR_NOT_APPLICABLE = "PR_NOT_APPLICABLE"
    PR_UNLIMITED = "PR_UNLIMITED"
    PR_LIMITED_OR_INCOMPLETE = "PR_LIMITED_OR_INCOMPLETE"

    def visit(
        self,
        pr_unknown: typing.Callable[[], T_Result],
        pr_none: typing.Callable[[], T_Result],
        pr_not_applicable: typing.Callable[[], T_Result],
        pr_unlimited: typing.Callable[[], T_Result],
        pr_limited_or_incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageExifIptcMetadataPropertyReleaseStatus.PR_UNKNOWN:
            return pr_unknown()
        if self is ImageExifIptcMetadataPropertyReleaseStatus.PR_NONE:
            return pr_none()
        if self is ImageExifIptcMetadataPropertyReleaseStatus.PR_NOT_APPLICABLE:
            return pr_not_applicable()
        if self is ImageExifIptcMetadataPropertyReleaseStatus.PR_UNLIMITED:
            return pr_unlimited()
        if self is ImageExifIptcMetadataPropertyReleaseStatus.PR_LIMITED_OR_INCOMPLETE:
            return pr_limited_or_incomplete()
