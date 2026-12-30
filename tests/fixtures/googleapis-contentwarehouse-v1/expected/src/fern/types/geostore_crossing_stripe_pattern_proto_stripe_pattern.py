

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreCrossingStripePatternProtoStripePattern(enum.StrEnum):
    UNKNOWN_STRIPE_PATTERN = "UNKNOWN_STRIPE_PATTERN"
    NO_STRIPE_PATTERN = "NO_STRIPE_PATTERN"
    LONGITUDINAL_STRIPE = "LONGITUDINAL_STRIPE"
    DIAGONAL_STRIPE = "DIAGONAL_STRIPE"
    LATERAL_STRIPE = "LATERAL_STRIPE"
    SINGLE_CROSSING_LINE = "SINGLE_CROSSING_LINE"
    DOUBLE_CROSSING_LINE = "DOUBLE_CROSSING_LINE"
    TRIANGLE_CROSSING_LINE_POINTING_LEFT = "TRIANGLE_CROSSING_LINE_POINTING_LEFT"
    TRIANGLE_CROSSING_LINE_POINTING_RIGHT = "TRIANGLE_CROSSING_LINE_POINTING_RIGHT"
    STRUCTURED_CROSSING_LINE = "STRUCTURED_CROSSING_LINE"

    def visit(
        self,
        unknown_stripe_pattern: typing.Callable[[], T_Result],
        no_stripe_pattern: typing.Callable[[], T_Result],
        longitudinal_stripe: typing.Callable[[], T_Result],
        diagonal_stripe: typing.Callable[[], T_Result],
        lateral_stripe: typing.Callable[[], T_Result],
        single_crossing_line: typing.Callable[[], T_Result],
        double_crossing_line: typing.Callable[[], T_Result],
        triangle_crossing_line_pointing_left: typing.Callable[[], T_Result],
        triangle_crossing_line_pointing_right: typing.Callable[[], T_Result],
        structured_crossing_line: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreCrossingStripePatternProtoStripePattern.UNKNOWN_STRIPE_PATTERN:
            return unknown_stripe_pattern()
        if self is GeostoreCrossingStripePatternProtoStripePattern.NO_STRIPE_PATTERN:
            return no_stripe_pattern()
        if self is GeostoreCrossingStripePatternProtoStripePattern.LONGITUDINAL_STRIPE:
            return longitudinal_stripe()
        if self is GeostoreCrossingStripePatternProtoStripePattern.DIAGONAL_STRIPE:
            return diagonal_stripe()
        if self is GeostoreCrossingStripePatternProtoStripePattern.LATERAL_STRIPE:
            return lateral_stripe()
        if self is GeostoreCrossingStripePatternProtoStripePattern.SINGLE_CROSSING_LINE:
            return single_crossing_line()
        if self is GeostoreCrossingStripePatternProtoStripePattern.DOUBLE_CROSSING_LINE:
            return double_crossing_line()
        if self is GeostoreCrossingStripePatternProtoStripePattern.TRIANGLE_CROSSING_LINE_POINTING_LEFT:
            return triangle_crossing_line_pointing_left()
        if self is GeostoreCrossingStripePatternProtoStripePattern.TRIANGLE_CROSSING_LINE_POINTING_RIGHT:
            return triangle_crossing_line_pointing_right()
        if self is GeostoreCrossingStripePatternProtoStripePattern.STRUCTURED_CROSSING_LINE:
            return structured_crossing_line()
