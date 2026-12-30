

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFoodMenuItemOptionProtoSpiciness(enum.StrEnum):
    SPICINESS_NONE = "SPICINESS_NONE"
    SPICINESS_MILD = "SPICINESS_MILD"
    SPICINESS_MEDIUM = "SPICINESS_MEDIUM"
    SPICINESS_HOT = "SPICINESS_HOT"

    def visit(
        self,
        spiciness_none: typing.Callable[[], T_Result],
        spiciness_mild: typing.Callable[[], T_Result],
        spiciness_medium: typing.Callable[[], T_Result],
        spiciness_hot: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreFoodMenuItemOptionProtoSpiciness.SPICINESS_NONE:
            return spiciness_none()
        if self is GeostoreFoodMenuItemOptionProtoSpiciness.SPICINESS_MILD:
            return spiciness_mild()
        if self is GeostoreFoodMenuItemOptionProtoSpiciness.SPICINESS_MEDIUM:
            return spiciness_medium()
        if self is GeostoreFoodMenuItemOptionProtoSpiciness.SPICINESS_HOT:
            return spiciness_hot()
