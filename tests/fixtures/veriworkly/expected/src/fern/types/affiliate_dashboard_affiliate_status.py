

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AffiliateDashboardAffiliateStatus(enum.StrEnum):
    NOT_ENROLLED = "NOT_ENROLLED"
    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"

    def visit(
        self,
        not_enrolled: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AffiliateDashboardAffiliateStatus.NOT_ENROLLED:
            return not_enrolled()
        if self is AffiliateDashboardAffiliateStatus.PENDING:
            return pending()
        if self is AffiliateDashboardAffiliateStatus.ACTIVE:
            return active()
        if self is AffiliateDashboardAffiliateStatus.SUSPENDED:
            return suspended()
