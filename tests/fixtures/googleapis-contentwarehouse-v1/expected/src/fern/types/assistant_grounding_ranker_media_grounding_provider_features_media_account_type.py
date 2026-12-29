

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType(enum.StrEnum):
    """
    Account Type of the user for the provider
    """

    ANONYMOUS_ACCOUNT = "ANONYMOUS_ACCOUNT"
    BASIC_SUBSCRIPTION = "BASIC_SUBSCRIPTION"
    PREMIUM_SUBSCRIPTION = "PREMIUM_SUBSCRIPTION"
    FREE_CONTENT = "FREE_CONTENT"

    def visit(
        self,
        anonymous_account: typing.Callable[[], T_Result],
        basic_subscription: typing.Callable[[], T_Result],
        premium_subscription: typing.Callable[[], T_Result],
        free_content: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType.ANONYMOUS_ACCOUNT:
            return anonymous_account()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType.BASIC_SUBSCRIPTION:
            return basic_subscription()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType.PREMIUM_SUBSCRIPTION:
            return premium_subscription()
        if self is AssistantGroundingRankerMediaGroundingProviderFeaturesMediaAccountType.FREE_CONTENT:
            return free_content()
