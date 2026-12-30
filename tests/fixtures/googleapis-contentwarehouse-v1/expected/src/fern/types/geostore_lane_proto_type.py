

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreLaneProtoType(enum.StrEnum):
    """
    clang-format on
    """

    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    TYPE_NORMAL = "TYPE_NORMAL"
    TYPE_PASSING = "TYPE_PASSING"
    TYPE_LEFT_TURN = "TYPE_LEFT_TURN"
    TYPE_LEFT_TURN_OFF = "TYPE_LEFT_TURN_OFF"
    TYPE_LEFT_TURN_ON_OFF = "TYPE_LEFT_TURN_ON_OFF"
    TYPE_RIGHT_TURN = "TYPE_RIGHT_TURN"
    TYPE_RIGHT_TURN_OFF = "TYPE_RIGHT_TURN_OFF"
    TYPE_RIGHT_TURN_ON_OFF = "TYPE_RIGHT_TURN_ON_OFF"
    TYPE_BICYCLE = "TYPE_BICYCLE"
    TYPE_PARKING = "TYPE_PARKING"
    TYPE_PARKING_IMPLIED = "TYPE_PARKING_IMPLIED"
    TYPE_PARKING_MARKED = "TYPE_PARKING_MARKED"
    TYPE_EXIT_ENTRANCE = "TYPE_EXIT_ENTRANCE"
    TYPE_EXIT_LANE = "TYPE_EXIT_LANE"
    TYPE_ENTRANCE_LANE = "TYPE_ENTRANCE_LANE"
    TYPE_PEDESTRIAN = "TYPE_PEDESTRIAN"
    TYPE_SIDEWALK_SHOULDER = "TYPE_SIDEWALK_SHOULDER"
    TYPE_VEHICLE_SHOULDER = "TYPE_VEHICLE_SHOULDER"
    TYPE_OFFSET = "TYPE_OFFSET"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        type_normal: typing.Callable[[], T_Result],
        type_passing: typing.Callable[[], T_Result],
        type_left_turn: typing.Callable[[], T_Result],
        type_left_turn_off: typing.Callable[[], T_Result],
        type_left_turn_on_off: typing.Callable[[], T_Result],
        type_right_turn: typing.Callable[[], T_Result],
        type_right_turn_off: typing.Callable[[], T_Result],
        type_right_turn_on_off: typing.Callable[[], T_Result],
        type_bicycle: typing.Callable[[], T_Result],
        type_parking: typing.Callable[[], T_Result],
        type_parking_implied: typing.Callable[[], T_Result],
        type_parking_marked: typing.Callable[[], T_Result],
        type_exit_entrance: typing.Callable[[], T_Result],
        type_exit_lane: typing.Callable[[], T_Result],
        type_entrance_lane: typing.Callable[[], T_Result],
        type_pedestrian: typing.Callable[[], T_Result],
        type_sidewalk_shoulder: typing.Callable[[], T_Result],
        type_vehicle_shoulder: typing.Callable[[], T_Result],
        type_offset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreLaneProtoType.TYPE_UNKNOWN:
            return type_unknown()
        if self is GeostoreLaneProtoType.TYPE_NORMAL:
            return type_normal()
        if self is GeostoreLaneProtoType.TYPE_PASSING:
            return type_passing()
        if self is GeostoreLaneProtoType.TYPE_LEFT_TURN:
            return type_left_turn()
        if self is GeostoreLaneProtoType.TYPE_LEFT_TURN_OFF:
            return type_left_turn_off()
        if self is GeostoreLaneProtoType.TYPE_LEFT_TURN_ON_OFF:
            return type_left_turn_on_off()
        if self is GeostoreLaneProtoType.TYPE_RIGHT_TURN:
            return type_right_turn()
        if self is GeostoreLaneProtoType.TYPE_RIGHT_TURN_OFF:
            return type_right_turn_off()
        if self is GeostoreLaneProtoType.TYPE_RIGHT_TURN_ON_OFF:
            return type_right_turn_on_off()
        if self is GeostoreLaneProtoType.TYPE_BICYCLE:
            return type_bicycle()
        if self is GeostoreLaneProtoType.TYPE_PARKING:
            return type_parking()
        if self is GeostoreLaneProtoType.TYPE_PARKING_IMPLIED:
            return type_parking_implied()
        if self is GeostoreLaneProtoType.TYPE_PARKING_MARKED:
            return type_parking_marked()
        if self is GeostoreLaneProtoType.TYPE_EXIT_ENTRANCE:
            return type_exit_entrance()
        if self is GeostoreLaneProtoType.TYPE_EXIT_LANE:
            return type_exit_lane()
        if self is GeostoreLaneProtoType.TYPE_ENTRANCE_LANE:
            return type_entrance_lane()
        if self is GeostoreLaneProtoType.TYPE_PEDESTRIAN:
            return type_pedestrian()
        if self is GeostoreLaneProtoType.TYPE_SIDEWALK_SHOULDER:
            return type_sidewalk_shoulder()
        if self is GeostoreLaneProtoType.TYPE_VEHICLE_SHOULDER:
            return type_vehicle_shoulder()
        if self is GeostoreLaneProtoType.TYPE_OFFSET:
            return type_offset()
