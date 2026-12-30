

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .billing_agreement import BillingAgreement
from .integration_details import IntegrationDetails
from .offline_onboarding_preference import OfflineOnboardingPreference
from .operation_operation import OperationOperation


class Operation(UniversalBaseModel):
    """
    The required operation to share data.
    """

    operation: OperationOperation = pydantic.Field()
    """
    The operation to enable for the customer. To enable the collection of the API permissions that you require to integrate with the customer, specify `API_INTEGRATION`. `BANK_ADDITION` is supported only for the US.
    """

    api_integration_preference: typing.Optional[IntegrationDetails] = None
    offline_onboarding_preference: typing.Optional[OfflineOnboardingPreference] = None
    billing_agreement: typing.Optional[BillingAgreement] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
