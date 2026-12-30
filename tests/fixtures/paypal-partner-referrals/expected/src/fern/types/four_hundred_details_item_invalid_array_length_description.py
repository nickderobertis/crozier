

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FourHundredDetailsItemInvalidArrayLengthDescription(enum.StrEnum):
    THE_NUMBER_OF_ITEMS_IN_AN_ARRAY_PARAMETER_IS_TOO_SMALL_OR_TOO_LARGE = (
        "the number of items in an array parameter is too small or too large"
    )

    def visit(
        self, the_number_of_items_in_an_array_parameter_is_too_small_or_too_large: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is FourHundredDetailsItemInvalidArrayLengthDescription.THE_NUMBER_OF_ITEMS_IN_AN_ARRAY_PARAMETER_IS_TOO_SMALL_OR_TOO_LARGE
        ):
            return the_number_of_items_in_an_array_parameter_is_too_small_or_too_large()
