

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ManagedPublicationRegistrationStatus(enum.StrEnum):
    ACTIVE = "active"
    PENDING_REVIEW = "pending_review"

    def visit(self, active: typing.Callable[[], T_Result], pending_review: typing.Callable[[], T_Result]) -> T_Result:
        if self is ManagedPublicationRegistrationStatus.ACTIVE:
            return active()
        if self is ManagedPublicationRegistrationStatus.PENDING_REVIEW:
            return pending_review()
