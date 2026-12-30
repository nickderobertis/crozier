

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRestrictionProtoScope(enum.StrEnum):
    """
    The scope that the restriction applies to. - SCOPE_DIRECTION means the segment/sibling pair is restricted in the direction of the segment that contains this RestrictionProto. For segment/sibling pairs with pedestrian facilities (and thus side-of-road routing) the RestrictionProto restricts both facilities in the direction of the segment (assuming that the restriction applies to travel mode TRAVEL_PEDESTRIAN). - SCOPE_SIDE means the RestrictionProto applies only to the side of road that the containing segment represents. That sibling's pedestrian facility is restricted in both directions. Schema constraints: - SCOPE_SIDE must be set if and only if travel_mode == [TRAVEL_PEDESTRIAN] and the segment containing the restriction has the pedestrian_facility field set and is not set to PEDESTRIAN_FACILITY_UNKNOWN. Such restrictions must have no subpath. - All other restrictions must have this field set to SCOPE_DIRECTION (whether explicitly or implicitly). This distinction is necessary for cases such as pedestrian facility on one-way segment/sibling roads.
    """

    SCOPE_DIRECTION = "SCOPE_DIRECTION"
    SCOPE_SIDE = "SCOPE_SIDE"

    def visit(
        self, scope_direction: typing.Callable[[], T_Result], scope_side: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreRestrictionProtoScope.SCOPE_DIRECTION:
            return scope_direction()
        if self is GeostoreRestrictionProtoScope.SCOPE_SIDE:
            return scope_side()
