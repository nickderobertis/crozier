

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GiphyRatingType(enum.StrEnum):
    STRICT = "strict"
    MODERATE = "moderate"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self,
        strict: typing.Callable[[], T_Result],
        moderate: typing.Callable[[], T_Result],
        unknown_future_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GiphyRatingType.STRICT:
            return strict()
        if self is GiphyRatingType.MODERATE:
            return moderate()
        if self is GiphyRatingType.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
