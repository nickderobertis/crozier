

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThreeDSecureRequestExemptionType(enum.StrEnum):
    """
    SCA exemption type to request (not guaranteed by issuer)
    """

    LOW_VALUE = "low_value"
    TRUSTED_BENEFICIARY = "trusted_beneficiary"
    TRANSACTION_RISK_ANALYSIS = "transaction_risk_analysis"
    RECURRING = "recurring"

    def visit(
        self,
        low_value: typing.Callable[[], T_Result],
        trusted_beneficiary: typing.Callable[[], T_Result],
        transaction_risk_analysis: typing.Callable[[], T_Result],
        recurring: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ThreeDSecureRequestExemptionType.LOW_VALUE:
            return low_value()
        if self is ThreeDSecureRequestExemptionType.TRUSTED_BENEFICIARY:
            return trusted_beneficiary()
        if self is ThreeDSecureRequestExemptionType.TRANSACTION_RISK_ANALYSIS:
            return transaction_risk_analysis()
        if self is ThreeDSecureRequestExemptionType.RECURRING:
            return recurring()
