

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSpeedLimitProtoSourceType(enum.StrEnum):
    """
    The source of the speed limit.
    """

    SPEED_LIMIT_SOURCE_TYPE_UNKNOWN = "SPEED_LIMIT_SOURCE_TYPE_UNKNOWN"
    EXPLICIT = "EXPLICIT"
    IMPLICIT = "IMPLICIT"

    def visit(
        self,
        speed_limit_source_type_unknown: typing.Callable[[], T_Result],
        explicit: typing.Callable[[], T_Result],
        implicit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSpeedLimitProtoSourceType.SPEED_LIMIT_SOURCE_TYPE_UNKNOWN:
            return speed_limit_source_type_unknown()
        if self is GeostoreSpeedLimitProtoSourceType.EXPLICIT:
            return explicit()
        if self is GeostoreSpeedLimitProtoSourceType.IMPLICIT:
            return implicit()
