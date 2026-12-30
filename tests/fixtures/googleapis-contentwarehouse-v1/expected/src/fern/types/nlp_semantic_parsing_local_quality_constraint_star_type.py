

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalQualityConstraintStarType(enum.StrEnum):
    HOTEL_CLASS = "HOTEL_CLASS"
    USER_RATING = "USER_RATING"

    def visit(self, hotel_class: typing.Callable[[], T_Result], user_rating: typing.Callable[[], T_Result]) -> T_Result:
        if self is NlpSemanticParsingLocalQualityConstraintStarType.HOTEL_CLASS:
            return hotel_class()
        if self is NlpSemanticParsingLocalQualityConstraintStarType.USER_RATING:
            return user_rating()
