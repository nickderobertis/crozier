

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreviouslyvoidedDescription(enum.StrEnum):
    AUTHORIZATION_HAS_BEEN_PREVIOUSLY_VOIDED_AND_HENCE_CANNOT_BE_VOIDED_AGAIN = (
        "Authorization has been previously voided and hence cannot be voided again."
    )

    def visit(
        self, authorization_has_been_previously_voided_and_hence_cannot_be_voided_again: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is PreviouslyvoidedDescription.AUTHORIZATION_HAS_BEEN_PREVIOUSLY_VOIDED_AND_HENCE_CANNOT_BE_VOIDED_AGAIN
        ):
            return authorization_has_been_previously_voided_and_hence_cannot_be_voided_again()
