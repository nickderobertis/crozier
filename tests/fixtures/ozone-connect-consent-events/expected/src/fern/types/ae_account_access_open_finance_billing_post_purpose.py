

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAccountAccessOpenFinanceBillingPostPurpose(enum.StrEnum):
    """
    Purpose of data sharing request
    """

    ACCOUNT_AGGREGATION = "AccountAggregation"
    RISK_ASSESSMENT = "RiskAssessment"
    TAX_FILING = "TaxFiling"
    ONBOARDING = "Onboarding"
    VERIFICATION = "Verification"
    QUOTE_COMPARISON = "QuoteComparison"
    BUDGETING_ANALYSIS = "BudgetingAnalysis"
    FINANCIAL_ADVICE = "FinancialAdvice"
    AUDIT_RECONCILIATION = "AuditReconciliation"

    def visit(
        self,
        account_aggregation: typing.Callable[[], T_Result],
        risk_assessment: typing.Callable[[], T_Result],
        tax_filing: typing.Callable[[], T_Result],
        onboarding: typing.Callable[[], T_Result],
        verification: typing.Callable[[], T_Result],
        quote_comparison: typing.Callable[[], T_Result],
        budgeting_analysis: typing.Callable[[], T_Result],
        financial_advice: typing.Callable[[], T_Result],
        audit_reconciliation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.ACCOUNT_AGGREGATION:
            return account_aggregation()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.RISK_ASSESSMENT:
            return risk_assessment()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.TAX_FILING:
            return tax_filing()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.ONBOARDING:
            return onboarding()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.VERIFICATION:
            return verification()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.QUOTE_COMPARISON:
            return quote_comparison()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.BUDGETING_ANALYSIS:
            return budgeting_analysis()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.FINANCIAL_ADVICE:
            return financial_advice()
        if self is AeAccountAccessOpenFinanceBillingPostPurpose.AUDIT_RECONCILIATION:
            return audit_reconciliation()
