

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubscriptionType(enum.StrEnum):
    MOBILITY_PROCEDURE_SUBSCRIPTION = "MobilityProcedureSubscription"
    ADJACENT_APP_INFO_SUBSCRIPTION = "AdjacentAppInfoSubscription"

    def visit(
        self,
        mobility_procedure_subscription: typing.Callable[[], T_Result],
        adjacent_app_info_subscription: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubscriptionType.MOBILITY_PROCEDURE_SUBSCRIPTION:
            return mobility_procedure_subscription()
        if self is SubscriptionType.ADJACENT_APP_INFO_SUBSCRIPTION:
            return adjacent_app_info_subscription()
