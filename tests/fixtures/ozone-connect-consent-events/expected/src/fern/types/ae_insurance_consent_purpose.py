

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeInsuranceConsentPurpose(enum.StrEnum):
    INSURANCE_POLICY_AGGREGATION = "InsurancePolicyAggregation"
    PERSONAL_FINANCE_MANAGER = "PersonalFinanceManager"
    CREDIT_ASSESSMENT = "CreditAssessment"
    MOTOR_INSURANCE_QUOTE = "MotorInsuranceQuote"
    ENTERPRISE_FINANCIAL_MANAGEMENT = "EnterpriseFinancialManagement"
    OTHER = "Other"

    def visit(
        self,
        insurance_policy_aggregation: typing.Callable[[], T_Result],
        personal_finance_manager: typing.Callable[[], T_Result],
        credit_assessment: typing.Callable[[], T_Result],
        motor_insurance_quote: typing.Callable[[], T_Result],
        enterprise_financial_management: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeInsuranceConsentPurpose.INSURANCE_POLICY_AGGREGATION:
            return insurance_policy_aggregation()
        if self is AeInsuranceConsentPurpose.PERSONAL_FINANCE_MANAGER:
            return personal_finance_manager()
        if self is AeInsuranceConsentPurpose.CREDIT_ASSESSMENT:
            return credit_assessment()
        if self is AeInsuranceConsentPurpose.MOTOR_INSURANCE_QUOTE:
            return motor_insurance_quote()
        if self is AeInsuranceConsentPurpose.ENTERPRISE_FINANCIAL_MANAGEMENT:
            return enterprise_financial_management()
        if self is AeInsuranceConsentPurpose.OTHER:
            return other()
