

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CannotbevoidedDescription(enum.StrEnum):
    A_REAUTHORIZATION_CANNOT_BE_VOIDED_PLEASE_VOID_THE_ORIGINAL_PARENT_AUTHORIZATION = (
        "A reauthorization cannot be voided. Please void the original parent authorization."
    )

    def visit(
        self,
        a_reauthorization_cannot_be_voided_please_void_the_original_parent_authorization: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is CannotbevoidedDescription.A_REAUTHORIZATION_CANNOT_BE_VOIDED_PLEASE_VOID_THE_ORIGINAL_PARENT_AUTHORIZATION
        ):
            return a_reauthorization_cannot_be_voided_please_void_the_original_parent_authorization()
