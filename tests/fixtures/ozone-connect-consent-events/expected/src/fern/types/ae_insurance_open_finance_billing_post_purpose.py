

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeInsuranceOpenFinanceBillingPostPurpose(enum.StrEnum):
    """
    Purpose of data sharing request
    """

    ACCOUNT_AGGREGATION = "AccountAggregation"
    RISK_ASSESSMENT = "RiskAssessment"
    PREMIUM_HISTORY = "PremiumHistory"
    CLAIM_HISTORY = "ClaimHistory"
    ONBOARDING = "Onboarding"
    VERIFICATION = "Verification"
    QUOTE_COMPARISON = "QuoteComparison"
    FINANCIAL_ADVICE = "FinancialAdvice"

    def visit(
        self,
        account_aggregation: typing.Callable[[], T_Result],
        risk_assessment: typing.Callable[[], T_Result],
        premium_history: typing.Callable[[], T_Result],
        claim_history: typing.Callable[[], T_Result],
        onboarding: typing.Callable[[], T_Result],
        verification: typing.Callable[[], T_Result],
        quote_comparison: typing.Callable[[], T_Result],
        financial_advice: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeInsuranceOpenFinanceBillingPostPurpose.ACCOUNT_AGGREGATION:
            return account_aggregation()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.RISK_ASSESSMENT:
            return risk_assessment()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.PREMIUM_HISTORY:
            return premium_history()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.CLAIM_HISTORY:
            return claim_history()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.ONBOARDING:
            return onboarding()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.VERIFICATION:
            return verification()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.QUOTE_COMPARISON:
            return quote_comparison()
        if self is AeInsuranceOpenFinanceBillingPostPurpose.FINANCIAL_ADVICE:
            return financial_advice()
