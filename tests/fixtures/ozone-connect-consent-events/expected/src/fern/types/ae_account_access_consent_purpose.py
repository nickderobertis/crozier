

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAccountAccessConsentPurpose(enum.StrEnum):
    ACCOUNT_AGGREGATION = "Account Aggregation"
    PERSONAL_FINANCE_MANAGER = "Personal Finance Manager"
    CREDIT_ASSESSMENT = "Credit Assessment"
    TAX_FILING = "Tax Filing"
    ENTERPRISE_FINANCIAL_MANAGEMENT = "Enterprise Financial Management"
    OTHER = "Other"

    def visit(
        self,
        account_aggregation: typing.Callable[[], T_Result],
        personal_finance_manager: typing.Callable[[], T_Result],
        credit_assessment: typing.Callable[[], T_Result],
        tax_filing: typing.Callable[[], T_Result],
        enterprise_financial_management: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAccountAccessConsentPurpose.ACCOUNT_AGGREGATION:
            return account_aggregation()
        if self is AeAccountAccessConsentPurpose.PERSONAL_FINANCE_MANAGER:
            return personal_finance_manager()
        if self is AeAccountAccessConsentPurpose.CREDIT_ASSESSMENT:
            return credit_assessment()
        if self is AeAccountAccessConsentPurpose.TAX_FILING:
            return tax_filing()
        if self is AeAccountAccessConsentPurpose.ENTERPRISE_FINANCIAL_MANAGEMENT:
            return enterprise_financial_management()
        if self is AeAccountAccessConsentPurpose.OTHER:
            return other()
