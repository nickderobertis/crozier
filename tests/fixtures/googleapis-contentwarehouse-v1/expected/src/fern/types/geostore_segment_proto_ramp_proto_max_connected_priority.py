

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoRampProtoMaxConnectedPriority(enum.StrEnum):
    """
    The highest priority of any TYPE_ROAD endpoint segment which is transitively connected to this ramp via other ramp segments. For instance, if we have two roads connected through a series of ramps (omitting intersections): Road(P=96)-> Ramp 1 -> Ramp 2 -> Ramp 3 -> Road(P=122) -> Road(P=144) The `max_connected_priority` of all three intermediary ramps is 122. It's not 144, since Road(P=144) is connected through another road, not a ramp. This differs from the usual `SegmentProto.priority` field, which contains the lowest priority across any connected road segment.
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
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_UNKNOWN:
            return priority_unknown()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_NON_TRAFFIC:
            return priority_non_traffic()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_TERMINAL:
            return priority_terminal()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_LOCAL:
            return priority_local()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_MINOR_ARTERIAL:
            return priority_minor_arterial()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_MAJOR_ARTERIAL:
            return priority_major_arterial()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_SECONDARY_ROAD:
            return priority_secondary_road()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_PRIMARY_HIGHWAY:
            return priority_primary_highway()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_LIMITED_ACCESS:
            return priority_limited_access()
        if self is GeostoreSegmentProtoRampProtoMaxConnectedPriority.PRIORITY_CONTROLLED_ACCESS:
            return priority_controlled_access()
