

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AffiliateDashboardReferralsItemStatus(enum.StrEnum):
    PENDING = "PENDING"
    CONVERTED = "CONVERTED"

    def visit(self, pending: typing.Callable[[], T_Result], converted: typing.Callable[[], T_Result]) -> T_Result:
        if self is AffiliateDashboardReferralsItemStatus.PENDING:
            return pending()
        if self is AffiliateDashboardReferralsItemStatus.CONVERTED:
            return converted()
