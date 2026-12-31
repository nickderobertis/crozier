

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubscriptionConfigType(enum.StrEnum):
    """
    The type of subscribed notification.
    """

    PER_FEATURE = "PER_FEATURE"
    PER_TRANSACTION = "PER_TRANSACTION"
    CONTENT_CHANGE = "CONTENT_CHANGE"

    def visit(
        self,
        per_feature: typing.Callable[[], T_Result],
        per_transaction: typing.Callable[[], T_Result],
        content_change: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubscriptionConfigType.PER_FEATURE:
            return per_feature()
        if self is SubscriptionConfigType.PER_TRANSACTION:
            return per_transaction()
        if self is SubscriptionConfigType.CONTENT_CHANGE:
            return content_change()
