

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AmbassadorApplicationResponseDataAmbassadorStatus(enum.StrEnum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AmbassadorApplicationResponseDataAmbassadorStatus.PENDING:
            return pending()
        if self is AmbassadorApplicationResponseDataAmbassadorStatus.APPROVED:
            return approved()
        if self is AmbassadorApplicationResponseDataAmbassadorStatus.REJECTED:
            return rejected()
