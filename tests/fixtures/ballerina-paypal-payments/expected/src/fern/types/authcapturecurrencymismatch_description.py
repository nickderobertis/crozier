

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthcapturecurrencymismatchDescription(enum.StrEnum):
    CURRENCY_OF_CAPTURE_MUST_BE_THE_SAME_AS_CURRENCY_OF_AUTHORIZATION = (
        "Currency of capture must be the same as currency of authorization."
    )

    def visit(
        self, currency_of_capture_must_be_the_same_as_currency_of_authorization: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is AuthcapturecurrencymismatchDescription.CURRENCY_OF_CAPTURE_MUST_BE_THE_SAME_AS_CURRENCY_OF_AUTHORIZATION
        ):
            return currency_of_capture_must_be_the_same_as_currency_of_authorization()
