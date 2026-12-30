

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePhysicalLineProtoPattern(enum.StrEnum):
    UNKNOWN_DASH_PATTERN = "UNKNOWN_DASH_PATTERN"
    SOLID = "SOLID"
    DASHED = "DASHED"
    DOTTED = "DOTTED"
    DOTTED_DASHED = "DOTTED_DASHED"

    def visit(
        self,
        unknown_dash_pattern: typing.Callable[[], T_Result],
        solid: typing.Callable[[], T_Result],
        dashed: typing.Callable[[], T_Result],
        dotted: typing.Callable[[], T_Result],
        dotted_dashed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePhysicalLineProtoPattern.UNKNOWN_DASH_PATTERN:
            return unknown_dash_pattern()
        if self is GeostorePhysicalLineProtoPattern.SOLID:
            return solid()
        if self is GeostorePhysicalLineProtoPattern.DASHED:
            return dashed()
        if self is GeostorePhysicalLineProtoPattern.DOTTED:
            return dotted()
        if self is GeostorePhysicalLineProtoPattern.DOTTED_DASHED:
            return dotted_dashed()
