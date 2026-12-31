

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationStatusDetailsReason(enum.StrEnum):
    """
    The reason why the authorized status is `PENDING`.
    """

    PENDING_REVIEW = "PENDING_REVIEW"

    def visit(self, pending_review: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationStatusDetailsReason.PENDING_REVIEW:
            return pending_review()
