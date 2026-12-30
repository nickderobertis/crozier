

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreLaneProtoLaneDividerCrossing(enum.StrEnum):
    """
    clang-format on Whether the divider to the inside of this lane can be crossed. Note that we assume this is symmetric, and that this also describes whether someone in the next inside lane can cross to this one. The "inside" lane is the one with a lower lane_number. Note on lane markers: We do not model the painting, but only the resulting legality. There are many painted marker styles and colors that lead to the same legality. We expect Paint or Driveabout to render lanes stylized, with solid meaning "can't cross", and dashed meaning "can cross". Note on varying legality along segment: ALLOWED takes precedence - even if some small portion has a restriction (such as right before an intersection) , the lane change will be ALLOWED.
    """

    CROSSING_ALLOWED = "CROSSING_ALLOWED"
    CROSSING_DISALLOWED = "CROSSING_DISALLOWED"
    CROSSING_LEGALLY_DISALLOWED = "CROSSING_LEGALLY_DISALLOWED"
    CROSSING_PHYSICALLY_IMPOSSIBLE = "CROSSING_PHYSICALLY_IMPOSSIBLE"

    def visit(
        self,
        crossing_allowed: typing.Callable[[], T_Result],
        crossing_disallowed: typing.Callable[[], T_Result],
        crossing_legally_disallowed: typing.Callable[[], T_Result],
        crossing_physically_impossible: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreLaneProtoLaneDividerCrossing.CROSSING_ALLOWED:
            return crossing_allowed()
        if self is GeostoreLaneProtoLaneDividerCrossing.CROSSING_DISALLOWED:
            return crossing_disallowed()
        if self is GeostoreLaneProtoLaneDividerCrossing.CROSSING_LEGALLY_DISALLOWED:
            return crossing_legally_disallowed()
        if self is GeostoreLaneProtoLaneDividerCrossing.CROSSING_PHYSICALLY_IMPOSSIBLE:
            return crossing_physically_impossible()
