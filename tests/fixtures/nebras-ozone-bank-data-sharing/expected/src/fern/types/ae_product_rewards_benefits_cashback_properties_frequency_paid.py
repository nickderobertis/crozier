

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid(enum.StrEnum):
    """
    When the Cashback is paid to the customer.
    """

    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
    QUARTERLY = "Quarterly"
    HALF_YEARLY = "HalfYearly"
    ANNUALLY = "Annually"
    UPON_REQUEST = "UponRequest"
    OTHER = "Other"

    def visit(
        self,
        daily: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        quarterly: typing.Callable[[], T_Result],
        half_yearly: typing.Callable[[], T_Result],
        annually: typing.Callable[[], T_Result],
        upon_request: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.DAILY:
            return daily()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.WEEKLY:
            return weekly()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.MONTHLY:
            return monthly()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.QUARTERLY:
            return quarterly()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.HALF_YEARLY:
            return half_yearly()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.ANNUALLY:
            return annually()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.UPON_REQUEST:
            return upon_request()
        if self is AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid.OTHER:
            return other()
