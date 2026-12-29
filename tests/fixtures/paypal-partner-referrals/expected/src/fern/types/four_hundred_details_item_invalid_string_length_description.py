

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FourHundredDetailsItemInvalidStringLengthDescription(enum.StrEnum):
    THE_VALUE_OF_A_FIELD_IS_EITHER_TOO_SHORT_OR_TOO_LONG = "the value of a field is either too short or too long"

    def visit(self, the_value_of_a_field_is_either_too_short_or_too_long: typing.Callable[[], T_Result]) -> T_Result:
        if (
            self
            is FourHundredDetailsItemInvalidStringLengthDescription.THE_VALUE_OF_A_FIELD_IS_EITHER_TOO_SHORT_OR_TOO_LONG
        ):
            return the_value_of_a_field_is_either_too_short_or_too_long()
