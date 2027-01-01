

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreviouslycapturedDescription(enum.StrEnum):
    AUTHORIZATION_HAS_BEEN_PREVIOUSLY_CAPTURED_AND_HENCE_CANNOT_BE_VOIDED = (
        "Authorization has been previously captured and hence cannot be voided."
    )

    def visit(
        self, authorization_has_been_previously_captured_and_hence_cannot_be_voided: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PreviouslycapturedDescription.AUTHORIZATION_HAS_BEEN_PREVIOUSLY_CAPTURED_AND_HENCE_CANNOT_BE_VOIDED:
            return authorization_has_been_previously_captured_and_hence_cannot_be_voided()
