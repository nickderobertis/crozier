

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeDirectDebitFrequency(enum.StrEnum):
    """
    Specifies the frequency of the Direct Debit collections to the User 1 account.
    """

    ANNUAL = "Annual"
    DAILY = "Daily"
    FORTNIGHTLY = "Fortnightly"
    HALF_YEARLY = "HalfYearly"
    MONTHLY = "Monthly"
    NOT_KNOWN = "NotKnown"
    QUARTERLY = "Quarterly"
    WEEKLY = "Weekly"

    def visit(
        self,
        annual: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        fortnightly: typing.Callable[[], T_Result],
        half_yearly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        not_known: typing.Callable[[], T_Result],
        quarterly: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeDirectDebitFrequency.ANNUAL:
            return annual()
        if self is CbuaeDirectDebitFrequency.DAILY:
            return daily()
        if self is CbuaeDirectDebitFrequency.FORTNIGHTLY:
            return fortnightly()
        if self is CbuaeDirectDebitFrequency.HALF_YEARLY:
            return half_yearly()
        if self is CbuaeDirectDebitFrequency.MONTHLY:
            return monthly()
        if self is CbuaeDirectDebitFrequency.NOT_KNOWN:
            return not_known()
        if self is CbuaeDirectDebitFrequency.QUARTERLY:
            return quarterly()
        if self is CbuaeDirectDebitFrequency.WEEKLY:
            return weekly()
