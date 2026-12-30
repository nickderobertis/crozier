

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ManagedAccountDtoState(enum.StrEnum):
    """
    ~
    """

    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    IN_REVIEW = "IN_REVIEW"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        pending_verification: typing.Callable[[], T_Result],
        in_review: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ManagedAccountDtoState.ACTIVE:
            return active()
        if self is ManagedAccountDtoState.PENDING:
            return pending()
        if self is ManagedAccountDtoState.PENDING_VERIFICATION:
            return pending_verification()
        if self is ManagedAccountDtoState.IN_REVIEW:
            return in_review()
