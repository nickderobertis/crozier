

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoPriority(enum.StrEnum):
    """
    LINT.ThenChange(//depot/google3/maps/pathfinder/pgraph/pgraph-segment-categories.cc)
    """

    PRIORITY_UNKNOWN = "PRIORITY_UNKNOWN"
    PRIORITY_NON_TRAFFIC = "PRIORITY_NON_TRAFFIC"
    PRIORITY_TERMINAL = "PRIORITY_TERMINAL"
    PRIORITY_LOCAL = "PRIORITY_LOCAL"
    PRIORITY_MINOR_ARTERIAL = "PRIORITY_MINOR_ARTERIAL"
    PRIORITY_MAJOR_ARTERIAL = "PRIORITY_MAJOR_ARTERIAL"
    PRIORITY_SECONDARY_ROAD = "PRIORITY_SECONDARY_ROAD"
    PRIORITY_PRIMARY_HIGHWAY = "PRIORITY_PRIMARY_HIGHWAY"
    PRIORITY_LIMITED_ACCESS = "PRIORITY_LIMITED_ACCESS"
    PRIORITY_CONTROLLED_ACCESS = "PRIORITY_CONTROLLED_ACCESS"

    def visit(
        self,
        priority_unknown: typing.Callable[[], T_Result],
        priority_non_traffic: typing.Callable[[], T_Result],
        priority_terminal: typing.Callable[[], T_Result],
        priority_local: typing.Callable[[], T_Result],
        priority_minor_arterial: typing.Callable[[], T_Result],
        priority_major_arterial: typing.Callable[[], T_Result],
        priority_secondary_road: typing.Callable[[], T_Result],
        priority_primary_highway: typing.Callable[[], T_Result],
        priority_limited_access: typing.Callable[[], T_Result],
        priority_controlled_access: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoPriority.PRIORITY_UNKNOWN:
            return priority_unknown()
        if self is GeostoreSegmentProtoPriority.PRIORITY_NON_TRAFFIC:
            return priority_non_traffic()
        if self is GeostoreSegmentProtoPriority.PRIORITY_TERMINAL:
            return priority_terminal()
        if self is GeostoreSegmentProtoPriority.PRIORITY_LOCAL:
            return priority_local()
        if self is GeostoreSegmentProtoPriority.PRIORITY_MINOR_ARTERIAL:
            return priority_minor_arterial()
        if self is GeostoreSegmentProtoPriority.PRIORITY_MAJOR_ARTERIAL:
            return priority_major_arterial()
        if self is GeostoreSegmentProtoPriority.PRIORITY_SECONDARY_ROAD:
            return priority_secondary_road()
        if self is GeostoreSegmentProtoPriority.PRIORITY_PRIMARY_HIGHWAY:
            return priority_primary_highway()
        if self is GeostoreSegmentProtoPriority.PRIORITY_LIMITED_ACCESS:
            return priority_limited_access()
        if self is GeostoreSegmentProtoPriority.PRIORITY_CONTROLLED_ACCESS:
            return priority_controlled_access()
