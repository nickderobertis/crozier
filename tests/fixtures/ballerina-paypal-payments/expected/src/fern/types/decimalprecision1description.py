

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Decimalprecision1Description(enum.StrEnum):
    IF_THE_CURRENCY_SUPPORTS_DECIMALS_ONLY_TWO_DECIMAL_PLACE_PRECISION_IS_SUPPORTED = (
        "If the currency supports decimals, only two decimal place precision is supported."
    )

    def visit(
        self,
        if_the_currency_supports_decimals_only_two_decimal_place_precision_is_supported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is Decimalprecision1Description.IF_THE_CURRENCY_SUPPORTS_DECIMALS_ONLY_TWO_DECIMAL_PLACE_PRECISION_IS_SUPPORTED
        ):
            return if_the_currency_supports_decimals_only_two_decimal_place_precision_is_supported()
