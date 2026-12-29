

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationOperation(enum.StrEnum):
    """
    The operation to enable for the customer. To enable the collection of the API permissions that you require to integrate with the customer, specify `API_INTEGRATION`. `BANK_ADDITION` is supported only for the US.
    """

    API_INTEGRATION = "API_INTEGRATION"
    BANK_ADDITION = "BANK_ADDITION"
    BILLING_AGREEMENT = "BILLING_AGREEMENT"
    CONTEXTUAL_MARKETING_CONSENT = "CONTEXTUAL_MARKETING_CONSENT"
    OFFLINE_ONBOARDING = "OFFLINE_ONBOARDING"
    SALESFORCE_REFERRAL = "SALESFORCE_REFERRAL"

    def visit(
        self,
        api_integration: typing.Callable[[], T_Result],
        bank_addition: typing.Callable[[], T_Result],
        billing_agreement: typing.Callable[[], T_Result],
        contextual_marketing_consent: typing.Callable[[], T_Result],
        offline_onboarding: typing.Callable[[], T_Result],
        salesforce_referral: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OperationOperation.API_INTEGRATION:
            return api_integration()
        if self is OperationOperation.BANK_ADDITION:
            return bank_addition()
        if self is OperationOperation.BILLING_AGREEMENT:
            return billing_agreement()
        if self is OperationOperation.CONTEXTUAL_MARKETING_CONSENT:
            return contextual_marketing_consent()
        if self is OperationOperation.OFFLINE_ONBOARDING:
            return offline_onboarding()
        if self is OperationOperation.SALESFORCE_REFERRAL:
            return salesforce_referral()
