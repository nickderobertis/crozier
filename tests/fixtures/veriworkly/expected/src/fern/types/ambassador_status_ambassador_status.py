

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AmbassadorStatusAmbassadorStatus(enum.StrEnum):
    NONE = "NONE"
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AmbassadorStatusAmbassadorStatus.NONE:
            return none()
        if self is AmbassadorStatusAmbassadorStatus.PENDING:
            return pending()
        if self is AmbassadorStatusAmbassadorStatus.APPROVED:
            return approved()
        if self is AmbassadorStatusAmbassadorStatus.REJECTED:
            return rejected()
