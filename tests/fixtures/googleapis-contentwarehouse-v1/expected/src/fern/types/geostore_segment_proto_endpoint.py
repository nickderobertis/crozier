

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoEndpoint(enum.StrEnum):
    """
    clang-format on
    """

    ENDPOINT_UNKNOWN = "ENDPOINT_UNKNOWN"
    ENDPOINT_UNRESTRICTED = "ENDPOINT_UNRESTRICTED"
    ENDPOINT_UNCONTROLLED = "ENDPOINT_UNCONTROLLED"
    ENDPOINT_STOP_SIGN = "ENDPOINT_STOP_SIGN"
    ENDPOINT_ALL_WAY_STOP = "ENDPOINT_ALL_WAY_STOP"
    ENDPOINT_TRAFFIC_LIGHT = "ENDPOINT_TRAFFIC_LIGHT"
    ENDPOINT_THREE_WAY = "ENDPOINT_THREE_WAY"
    ENDPOINT_FLASHING_RED = "ENDPOINT_FLASHING_RED"
    ENDPOINT_FLASHING_YELLOW = "ENDPOINT_FLASHING_YELLOW"
    ENDPOINT_YIELD = "ENDPOINT_YIELD"
    ENDPOINT_MERGE = "ENDPOINT_MERGE"
    ENDPOINT_ROUNDABOUT = "ENDPOINT_ROUNDABOUT"
    ENDPOINT_RAILROAD_CROSSING = "ENDPOINT_RAILROAD_CROSSING"
    ENDPOINT_NO_EXIT = "ENDPOINT_NO_EXIT"
    ENDPOINT_WRONG_WAY = "ENDPOINT_WRONG_WAY"
    ENDPOINT_TOLL_BOOTH = "ENDPOINT_TOLL_BOOTH"

    def visit(
        self,
        endpoint_unknown: typing.Callable[[], T_Result],
        endpoint_unrestricted: typing.Callable[[], T_Result],
        endpoint_uncontrolled: typing.Callable[[], T_Result],
        endpoint_stop_sign: typing.Callable[[], T_Result],
        endpoint_all_way_stop: typing.Callable[[], T_Result],
        endpoint_traffic_light: typing.Callable[[], T_Result],
        endpoint_three_way: typing.Callable[[], T_Result],
        endpoint_flashing_red: typing.Callable[[], T_Result],
        endpoint_flashing_yellow: typing.Callable[[], T_Result],
        endpoint_yield: typing.Callable[[], T_Result],
        endpoint_merge: typing.Callable[[], T_Result],
        endpoint_roundabout: typing.Callable[[], T_Result],
        endpoint_railroad_crossing: typing.Callable[[], T_Result],
        endpoint_no_exit: typing.Callable[[], T_Result],
        endpoint_wrong_way: typing.Callable[[], T_Result],
        endpoint_toll_booth: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_UNKNOWN:
            return endpoint_unknown()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_UNRESTRICTED:
            return endpoint_unrestricted()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_UNCONTROLLED:
            return endpoint_uncontrolled()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_STOP_SIGN:
            return endpoint_stop_sign()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_ALL_WAY_STOP:
            return endpoint_all_way_stop()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_TRAFFIC_LIGHT:
            return endpoint_traffic_light()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_THREE_WAY:
            return endpoint_three_way()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_FLASHING_RED:
            return endpoint_flashing_red()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_FLASHING_YELLOW:
            return endpoint_flashing_yellow()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_YIELD:
            return endpoint_yield()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_MERGE:
            return endpoint_merge()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_ROUNDABOUT:
            return endpoint_roundabout()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_RAILROAD_CROSSING:
            return endpoint_railroad_crossing()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_NO_EXIT:
            return endpoint_no_exit()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_WRONG_WAY:
            return endpoint_wrong_way()
        if self is GeostoreSegmentProtoEndpoint.ENDPOINT_TOLL_BOOTH:
            return endpoint_toll_booth()
