

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreBoundingMarkerProtoSide(enum.StrEnum):
    """
    Which side of the flowline does the marker occur on.
    """

    UNKNOWN = "UNKNOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        left: typing.Callable[[], T_Result],
        right: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreBoundingMarkerProtoSide.UNKNOWN:
            return unknown()
        if self is GeostoreBoundingMarkerProtoSide.LEFT:
            return left()
        if self is GeostoreBoundingMarkerProtoSide.RIGHT:
            return right()
