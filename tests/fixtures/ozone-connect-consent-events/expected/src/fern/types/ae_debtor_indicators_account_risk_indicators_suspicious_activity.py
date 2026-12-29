

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity(enum.StrEnum):
    """
    Indicates any suspicious activity associated with the account
    """

    NO_SUSPICIOUS_ACTIVITY = "NoSuspiciousActivity"
    SUSPICIOUS_ACTIVITY_DETECTED = "SuspiciousActivityDetected"

    def visit(
        self,
        no_suspicious_activity: typing.Callable[[], T_Result],
        suspicious_activity_detected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity.NO_SUSPICIOUS_ACTIVITY:
            return no_suspicious_activity()
        if self is AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity.SUSPICIOUS_ACTIVITY_DETECTED:
            return suspicious_activity_detected()
