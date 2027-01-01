

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Cannotbezeroornegative1Description(enum.StrEnum):
    MUST_BE_GREATER_THAN_ZERO_IF_THE_CURRENCY_SUPPORTS_DECIMALS_ONLY_TWO_DECIMAL_PLACE_PRECISION_IS_SUPPORTED = (
        "Must be greater than zero. If the currency supports decimals, only two decimal place precision is supported."
    )

    def visit(
        self,
        must_be_greater_than_zero_if_the_currency_supports_decimals_only_two_decimal_place_precision_is_supported: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is Cannotbezeroornegative1Description.MUST_BE_GREATER_THAN_ZERO_IF_THE_CURRENCY_SUPPORTS_DECIMALS_ONLY_TWO_DECIMAL_PLACE_PRECISION_IS_SUPPORTED
        ):
            return must_be_greater_than_zero_if_the_currency_supports_decimals_only_two_decimal_place_precision_is_supported()
