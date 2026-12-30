

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRoadSignComponentProtoSemanticType(enum.StrEnum):
    """
    The semantic type of sign.
    """

    ROAD_SIGN_SEMANTIC_TYPE_UNSPECIFIED = "ROAD_SIGN_SEMANTIC_TYPE_UNSPECIFIED"
    PRIORITY = "PRIORITY"
    PRIORITY_STOP = "PRIORITY_STOP"
    PRIORITY_STOP_AHEAD = "PRIORITY_STOP_AHEAD"
    PRIORITY_YIELD = "PRIORITY_YIELD"
    PRIORITY_YIELD_AHEAD = "PRIORITY_YIELD_AHEAD"
    SPEED_LIMIT = "SPEED_LIMIT"
    SPEED_LIMIT_START = "SPEED_LIMIT_START"
    SPEED_LIMIT_START_MAX = "SPEED_LIMIT_START_MAX"
    SPEED_LIMIT_START_MIN = "SPEED_LIMIT_START_MIN"
    SPEED_LIMIT_START_SCHOOL = "SPEED_LIMIT_START_SCHOOL"
    SPEED_LIMIT_START_ZONE = "SPEED_LIMIT_START_ZONE"
    SPEED_LIMIT_START_ADVISORY = "SPEED_LIMIT_START_ADVISORY"
    SPEED_LIMIT_START_AHEAD = "SPEED_LIMIT_START_AHEAD"
    SPEED_LIMIT_END = "SPEED_LIMIT_END"
    SPEED_LIMIT_END_MAX = "SPEED_LIMIT_END_MAX"
    SPEED_LIMIT_END_MIN = "SPEED_LIMIT_END_MIN"
    SPEED_LIMIT_END_SCHOOL = "SPEED_LIMIT_END_SCHOOL"
    SPEED_LIMIT_END_ZONE = "SPEED_LIMIT_END_ZONE"
    RESTRICTION = "RESTRICTION"
    RESTRICTION_TURN = "RESTRICTION_TURN"
    RESTRICTION_TURN_NO_RIGHT = "RESTRICTION_TURN_NO_RIGHT"
    RESTRICTION_TURN_NO_LEFT = "RESTRICTION_TURN_NO_LEFT"
    RESTRICTION_TURN_NO_U = "RESTRICTION_TURN_NO_U"
    RESTRICTION_TURN_NO_THRU = "RESTRICTION_TURN_NO_THRU"
    RESTRICTION_MOVEMENT = "RESTRICTION_MOVEMENT"
    RESTRICTION_MOVEMENT_PASSING = "RESTRICTION_MOVEMENT_PASSING"
    RESTRICTION_ACCESS = "RESTRICTION_ACCESS"
    RESTRICTION_ACCESS_NO_ENTRY = "RESTRICTION_ACCESS_NO_ENTRY"
    WARNING = "WARNING"
    WARNING_CROSSING = "WARNING_CROSSING"
    WARNING_CROSSING_CHILDREN = "WARNING_CROSSING_CHILDREN"
    WARNING_CROSSING_PEDESTRIAN = "WARNING_CROSSING_PEDESTRIAN"
    WARNING_CROSSING_RAILROAD = "WARNING_CROSSING_RAILROAD"
    WARNING_CROSSING_SCHOOL = "WARNING_CROSSING_SCHOOL"
    WARNING_ROAD_WORK = "WARNING_ROAD_WORK"
    INFO = "INFO"
    INFO_BOUNDARY = "INFO_BOUNDARY"
    INFO_BOUNDARY_BUILT_UP_AREA = "INFO_BOUNDARY_BUILT_UP_AREA"
    INFO_BOUNDARY_BUILT_UP_AREA_START = "INFO_BOUNDARY_BUILT_UP_AREA_START"
    INFO_BOUNDARY_BUILT_UP_AREA_END = "INFO_BOUNDARY_BUILT_UP_AREA_END"
    INFO_BOUNDARY_RESIDENTIAL = "INFO_BOUNDARY_RESIDENTIAL"
    INFO_BOUNDARY_RESIDENTIAL_START = "INFO_BOUNDARY_RESIDENTIAL_START"
    INFO_BOUNDARY_RESIDENTIAL_END = "INFO_BOUNDARY_RESIDENTIAL_END"
    INFO_TRANSIT = "INFO_TRANSIT"
    AUXILIARY = "AUXILIARY"
    AUXILIARY_ANIMAL = "AUXILIARY_ANIMAL"
    AUXILIARY_DIRECTION = "AUXILIARY_DIRECTION"
    AUXILIARY_DISTANCE = "AUXILIARY_DISTANCE"
    AUXILIARY_TIME = "AUXILIARY_TIME"
    AUXILIARY_WEATHER = "AUXILIARY_WEATHER"
    AUXILIARY_WEIGHT = "AUXILIARY_WEIGHT"
    AUXILIARY_VEHICLE = "AUXILIARY_VEHICLE"

    def visit(
        self,
        road_sign_semantic_type_unspecified: typing.Callable[[], T_Result],
        priority: typing.Callable[[], T_Result],
        priority_stop: typing.Callable[[], T_Result],
        priority_stop_ahead: typing.Callable[[], T_Result],
        priority_yield: typing.Callable[[], T_Result],
        priority_yield_ahead: typing.Callable[[], T_Result],
        speed_limit: typing.Callable[[], T_Result],
        speed_limit_start: typing.Callable[[], T_Result],
        speed_limit_start_max: typing.Callable[[], T_Result],
        speed_limit_start_min: typing.Callable[[], T_Result],
        speed_limit_start_school: typing.Callable[[], T_Result],
        speed_limit_start_zone: typing.Callable[[], T_Result],
        speed_limit_start_advisory: typing.Callable[[], T_Result],
        speed_limit_start_ahead: typing.Callable[[], T_Result],
        speed_limit_end: typing.Callable[[], T_Result],
        speed_limit_end_max: typing.Callable[[], T_Result],
        speed_limit_end_min: typing.Callable[[], T_Result],
        speed_limit_end_school: typing.Callable[[], T_Result],
        speed_limit_end_zone: typing.Callable[[], T_Result],
        restriction: typing.Callable[[], T_Result],
        restriction_turn: typing.Callable[[], T_Result],
        restriction_turn_no_right: typing.Callable[[], T_Result],
        restriction_turn_no_left: typing.Callable[[], T_Result],
        restriction_turn_no_u: typing.Callable[[], T_Result],
        restriction_turn_no_thru: typing.Callable[[], T_Result],
        restriction_movement: typing.Callable[[], T_Result],
        restriction_movement_passing: typing.Callable[[], T_Result],
        restriction_access: typing.Callable[[], T_Result],
        restriction_access_no_entry: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        warning_crossing: typing.Callable[[], T_Result],
        warning_crossing_children: typing.Callable[[], T_Result],
        warning_crossing_pedestrian: typing.Callable[[], T_Result],
        warning_crossing_railroad: typing.Callable[[], T_Result],
        warning_crossing_school: typing.Callable[[], T_Result],
        warning_road_work: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        info_boundary: typing.Callable[[], T_Result],
        info_boundary_built_up_area: typing.Callable[[], T_Result],
        info_boundary_built_up_area_start: typing.Callable[[], T_Result],
        info_boundary_built_up_area_end: typing.Callable[[], T_Result],
        info_boundary_residential: typing.Callable[[], T_Result],
        info_boundary_residential_start: typing.Callable[[], T_Result],
        info_boundary_residential_end: typing.Callable[[], T_Result],
        info_transit: typing.Callable[[], T_Result],
        auxiliary: typing.Callable[[], T_Result],
        auxiliary_animal: typing.Callable[[], T_Result],
        auxiliary_direction: typing.Callable[[], T_Result],
        auxiliary_distance: typing.Callable[[], T_Result],
        auxiliary_time: typing.Callable[[], T_Result],
        auxiliary_weather: typing.Callable[[], T_Result],
        auxiliary_weight: typing.Callable[[], T_Result],
        auxiliary_vehicle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRoadSignComponentProtoSemanticType.ROAD_SIGN_SEMANTIC_TYPE_UNSPECIFIED:
            return road_sign_semantic_type_unspecified()
        if self is GeostoreRoadSignComponentProtoSemanticType.PRIORITY:
            return priority()
        if self is GeostoreRoadSignComponentProtoSemanticType.PRIORITY_STOP:
            return priority_stop()
        if self is GeostoreRoadSignComponentProtoSemanticType.PRIORITY_STOP_AHEAD:
            return priority_stop_ahead()
        if self is GeostoreRoadSignComponentProtoSemanticType.PRIORITY_YIELD:
            return priority_yield()
        if self is GeostoreRoadSignComponentProtoSemanticType.PRIORITY_YIELD_AHEAD:
            return priority_yield_ahead()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT:
            return speed_limit()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START:
            return speed_limit_start()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START_MAX:
            return speed_limit_start_max()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START_MIN:
            return speed_limit_start_min()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START_SCHOOL:
            return speed_limit_start_school()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START_ZONE:
            return speed_limit_start_zone()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START_ADVISORY:
            return speed_limit_start_advisory()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_START_AHEAD:
            return speed_limit_start_ahead()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_END:
            return speed_limit_end()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_END_MAX:
            return speed_limit_end_max()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_END_MIN:
            return speed_limit_end_min()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_END_SCHOOL:
            return speed_limit_end_school()
        if self is GeostoreRoadSignComponentProtoSemanticType.SPEED_LIMIT_END_ZONE:
            return speed_limit_end_zone()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION:
            return restriction()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_TURN:
            return restriction_turn()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_TURN_NO_RIGHT:
            return restriction_turn_no_right()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_TURN_NO_LEFT:
            return restriction_turn_no_left()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_TURN_NO_U:
            return restriction_turn_no_u()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_TURN_NO_THRU:
            return restriction_turn_no_thru()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_MOVEMENT:
            return restriction_movement()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_MOVEMENT_PASSING:
            return restriction_movement_passing()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_ACCESS:
            return restriction_access()
        if self is GeostoreRoadSignComponentProtoSemanticType.RESTRICTION_ACCESS_NO_ENTRY:
            return restriction_access_no_entry()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING:
            return warning()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING_CROSSING:
            return warning_crossing()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING_CROSSING_CHILDREN:
            return warning_crossing_children()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING_CROSSING_PEDESTRIAN:
            return warning_crossing_pedestrian()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING_CROSSING_RAILROAD:
            return warning_crossing_railroad()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING_CROSSING_SCHOOL:
            return warning_crossing_school()
        if self is GeostoreRoadSignComponentProtoSemanticType.WARNING_ROAD_WORK:
            return warning_road_work()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO:
            return info()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY:
            return info_boundary()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY_BUILT_UP_AREA:
            return info_boundary_built_up_area()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY_BUILT_UP_AREA_START:
            return info_boundary_built_up_area_start()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY_BUILT_UP_AREA_END:
            return info_boundary_built_up_area_end()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY_RESIDENTIAL:
            return info_boundary_residential()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY_RESIDENTIAL_START:
            return info_boundary_residential_start()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_BOUNDARY_RESIDENTIAL_END:
            return info_boundary_residential_end()
        if self is GeostoreRoadSignComponentProtoSemanticType.INFO_TRANSIT:
            return info_transit()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY:
            return auxiliary()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_ANIMAL:
            return auxiliary_animal()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_DIRECTION:
            return auxiliary_direction()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_DISTANCE:
            return auxiliary_distance()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_TIME:
            return auxiliary_time()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_WEATHER:
            return auxiliary_weather()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_WEIGHT:
            return auxiliary_weight()
        if self is GeostoreRoadSignComponentProtoSemanticType.AUXILIARY_VEHICLE:
            return auxiliary_vehicle()
