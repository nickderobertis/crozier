

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSpeedLimitProtoCategory(enum.StrEnum):
    """
    The type of speed limit.
    """

    SPEED_LIMIT_CATEGORY_UNKNOWN = "SPEED_LIMIT_CATEGORY_UNKNOWN"
    NONE = "NONE"
    SCHOOL = "SCHOOL"
    CONSTRUCTION = "CONSTRUCTION"

    def visit(
        self,
        speed_limit_category_unknown: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        school: typing.Callable[[], T_Result],
        construction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSpeedLimitProtoCategory.SPEED_LIMIT_CATEGORY_UNKNOWN:
            return speed_limit_category_unknown()
        if self is GeostoreSpeedLimitProtoCategory.NONE:
            return none()
        if self is GeostoreSpeedLimitProtoCategory.SCHOOL:
            return school()
        if self is GeostoreSpeedLimitProtoCategory.CONSTRUCTION:
            return construction()
