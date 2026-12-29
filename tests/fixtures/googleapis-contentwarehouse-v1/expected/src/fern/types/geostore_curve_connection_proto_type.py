

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreCurveConnectionProtoType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    BEZIER = "BEZIER"
    CIRCLE = "CIRCLE"
    STRAIGHT_EDGE = "STRAIGHT_EDGE"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        bezier: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        straight_edge: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreCurveConnectionProtoType.UNSPECIFIED:
            return unspecified()
        if self is GeostoreCurveConnectionProtoType.BEZIER:
            return bezier()
        if self is GeostoreCurveConnectionProtoType.CIRCLE:
            return circle()
        if self is GeostoreCurveConnectionProtoType.STRAIGHT_EDGE:
            return straight_edge()
