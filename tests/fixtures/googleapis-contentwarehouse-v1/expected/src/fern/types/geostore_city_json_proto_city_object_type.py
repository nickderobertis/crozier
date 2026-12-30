

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreCityJsonProtoCityObjectType(enum.StrEnum):
    """
    Type of object represented, e.g. building.
    """

    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    BUILDING = "BUILDING"
    OTHER_CONSTRUCTION = "OTHER_CONSTRUCTION"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        building: typing.Callable[[], T_Result],
        other_construction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreCityJsonProtoCityObjectType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is GeostoreCityJsonProtoCityObjectType.BUILDING:
            return building()
        if self is GeostoreCityJsonProtoCityObjectType.OTHER_CONSTRUCTION:
            return other_construction()
