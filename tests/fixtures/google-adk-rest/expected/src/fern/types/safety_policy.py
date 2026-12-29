

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SafetyPolicy(enum.StrEnum):
    """
    SafetyPolicy
    """

    SAFETY_POLICY_UNSPECIFIED = "SAFETY_POLICY_UNSPECIFIED"
    FINANCIAL_TRANSACTIONS = "FINANCIAL_TRANSACTIONS"
    SENSITIVE_DATA_MODIFICATION = "SENSITIVE_DATA_MODIFICATION"
    COMMUNICATION_TOOL = "COMMUNICATION_TOOL"
    ACCOUNT_CREATION = "ACCOUNT_CREATION"
    DATA_MODIFICATION = "DATA_MODIFICATION"
    USER_CONSENT_MANAGEMENT = "USER_CONSENT_MANAGEMENT"
    LEGAL_TERMS_AND_AGREEMENTS = "LEGAL_TERMS_AND_AGREEMENTS"

    def visit(
        self,
        safety_policy_unspecified: typing.Callable[[], T_Result],
        financial_transactions: typing.Callable[[], T_Result],
        sensitive_data_modification: typing.Callable[[], T_Result],
        communication_tool: typing.Callable[[], T_Result],
        account_creation: typing.Callable[[], T_Result],
        data_modification: typing.Callable[[], T_Result],
        user_consent_management: typing.Callable[[], T_Result],
        legal_terms_and_agreements: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SafetyPolicy.SAFETY_POLICY_UNSPECIFIED:
            return safety_policy_unspecified()
        if self is SafetyPolicy.FINANCIAL_TRANSACTIONS:
            return financial_transactions()
        if self is SafetyPolicy.SENSITIVE_DATA_MODIFICATION:
            return sensitive_data_modification()
        if self is SafetyPolicy.COMMUNICATION_TOOL:
            return communication_tool()
        if self is SafetyPolicy.ACCOUNT_CREATION:
            return account_creation()
        if self is SafetyPolicy.DATA_MODIFICATION:
            return data_modification()
        if self is SafetyPolicy.USER_CONSENT_MANAGEMENT:
            return user_consent_management()
        if self is SafetyPolicy.LEGAL_TERMS_AND_AGREEMENTS:
            return legal_terms_and_agreements()
