

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Invalidstringmaxlength1Description(enum.StrEnum):
    THE_VALUE_OF_A_FIELD_IS_TOO_LONG = "The value of a field is too long."

    def visit(self, the_value_of_a_field_is_too_long: typing.Callable[[], T_Result]) -> T_Result:
        if self is Invalidstringmaxlength1Description.THE_VALUE_OF_A_FIELD_IS_TOO_LONG:
            return the_value_of_a_field_is_too_long()
