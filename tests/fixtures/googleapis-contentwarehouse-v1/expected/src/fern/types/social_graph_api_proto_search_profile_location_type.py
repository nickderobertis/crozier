

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoSearchProfileLocationType(enum.StrEnum):
    LOCATION_TYPE_UNKNOWN = "LOCATION_TYPE_UNKNOWN"
    HOMETOWN = "HOMETOWN"
    CURRENT = "CURRENT"
    PAST = "PAST"

    def visit(
        self,
        location_type_unknown: typing.Callable[[], T_Result],
        hometown: typing.Callable[[], T_Result],
        current: typing.Callable[[], T_Result],
        past: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoSearchProfileLocationType.LOCATION_TYPE_UNKNOWN:
            return location_type_unknown()
        if self is SocialGraphApiProtoSearchProfileLocationType.HOMETOWN:
            return hometown()
        if self is SocialGraphApiProtoSearchProfileLocationType.CURRENT:
            return current()
        if self is SocialGraphApiProtoSearchProfileLocationType.PAST:
            return past()
