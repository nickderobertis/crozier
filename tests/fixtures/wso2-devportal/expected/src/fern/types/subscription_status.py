

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubscriptionStatus(enum.StrEnum):
    BLOCKED = "BLOCKED"
    PROD_ONLY_BLOCKED = "PROD_ONLY_BLOCKED"
    UNBLOCKED = "UNBLOCKED"
    ON_HOLD = "ON_HOLD"
    REJECTED = "REJECTED"
    TIER_UPDATE_PENDING = "TIER_UPDATE_PENDING"
    DELETE_PENDING = "DELETE_PENDING"

    def visit(
        self,
        blocked: typing.Callable[[], T_Result],
        prod_only_blocked: typing.Callable[[], T_Result],
        unblocked: typing.Callable[[], T_Result],
        on_hold: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        tier_update_pending: typing.Callable[[], T_Result],
        delete_pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubscriptionStatus.BLOCKED:
            return blocked()
        if self is SubscriptionStatus.PROD_ONLY_BLOCKED:
            return prod_only_blocked()
        if self is SubscriptionStatus.UNBLOCKED:
            return unblocked()
        if self is SubscriptionStatus.ON_HOLD:
            return on_hold()
        if self is SubscriptionStatus.REJECTED:
            return rejected()
        if self is SubscriptionStatus.TIER_UPDATE_PENDING:
            return tier_update_pending()
        if self is SubscriptionStatus.DELETE_PENDING:
            return delete_pending()
