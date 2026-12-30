

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSkiTrailProtoType(enum.StrEnum):
    TYPE_ANY = "TYPE_ANY"
    TYPE_GLADE = "TYPE_GLADE"
    TYPE_TRAIL_TERRAIN = "TYPE_TRAIL_TERRAIN"
    TYPE_TRAIL = "TYPE_TRAIL"
    TYPE_RACE_COURSE = "TYPE_RACE_COURSE"
    TYPE_BOWL = "TYPE_BOWL"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_glade: typing.Callable[[], T_Result],
        type_trail_terrain: typing.Callable[[], T_Result],
        type_trail: typing.Callable[[], T_Result],
        type_race_course: typing.Callable[[], T_Result],
        type_bowl: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSkiTrailProtoType.TYPE_ANY:
            return type_any()
        if self is GeostoreSkiTrailProtoType.TYPE_GLADE:
            return type_glade()
        if self is GeostoreSkiTrailProtoType.TYPE_TRAIL_TERRAIN:
            return type_trail_terrain()
        if self is GeostoreSkiTrailProtoType.TYPE_TRAIL:
            return type_trail()
        if self is GeostoreSkiTrailProtoType.TYPE_RACE_COURSE:
            return type_race_course()
        if self is GeostoreSkiTrailProtoType.TYPE_BOWL:
            return type_bowl()
