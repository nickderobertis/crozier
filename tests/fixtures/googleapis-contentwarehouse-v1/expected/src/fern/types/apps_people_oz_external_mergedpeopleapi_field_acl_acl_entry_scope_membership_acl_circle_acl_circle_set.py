

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclCircleAclCircleSet(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    YOUR_CIRCLES = "YOUR_CIRCLES"
    EXTENDED_CIRCLES = "EXTENDED_CIRCLES"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        your_circles: typing.Callable[[], T_Result],
        extended_circles: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclCircleAclCircleSet.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclCircleAclCircleSet.YOUR_CIRCLES:
            return your_circles()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScopeMembershipAclCircleAclCircleSet.EXTENDED_CIRCLES
        ):
            return extended_circles()
