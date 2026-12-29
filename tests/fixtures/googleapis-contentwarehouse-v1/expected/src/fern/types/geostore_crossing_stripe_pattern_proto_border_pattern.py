

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreCrossingStripePatternProtoBorderPattern(enum.StrEnum):
    UNKNOWN_BORDER_PATTERN = "UNKNOWN_BORDER_PATTERN"
    NO_BORDER_PATTERN = "NO_BORDER_PATTERN"
    SOLID = "SOLID"
    DASHED = "DASHED"

    def visit(
        self,
        unknown_border_pattern: typing.Callable[[], T_Result],
        no_border_pattern: typing.Callable[[], T_Result],
        solid: typing.Callable[[], T_Result],
        dashed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreCrossingStripePatternProtoBorderPattern.UNKNOWN_BORDER_PATTERN:
            return unknown_border_pattern()
        if self is GeostoreCrossingStripePatternProtoBorderPattern.NO_BORDER_PATTERN:
            return no_border_pattern()
        if self is GeostoreCrossingStripePatternProtoBorderPattern.SOLID:
            return solid()
        if self is GeostoreCrossingStripePatternProtoBorderPattern.DASHED:
            return dashed()
