

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_and_currency import AeAmountAndCurrency
from .ae_service_initiation_long_lived_payment_consent_periodic_schedule import (
    AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule,
)


class AeServiceInitiationLongLivedPaymentConsent(UniversalBaseModel):
    """
    A Consent definition for defining Multi Payments
    """

    maximum_cumulative_value_of_payments: typing_extensions.Annotated[
        typing.Optional[AeAmountAndCurrency],
        FieldMetadata(alias="MaximumCumulativeValueOfPayments"),
        pydantic.Field(
            alias="MaximumCumulativeValueOfPayments",
            description="The maximum cumulative value of all successful payment rails executions under the Consent.\nEach successful payment rails execution amount (related to the Consent) is added to the total cumulative value of the Consent which cannot exceed the maximum value agreed with the User at the point of consent.",
        ),
    ] = None
    """
    The maximum cumulative value of all successful payment rails executions under the Consent.
    Each successful payment rails execution amount (related to the Consent) is added to the total cumulative value of the Consent which cannot exceed the maximum value agreed with the User at the point of consent.
    """

    maximum_cumulative_number_of_payments: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="MaximumCumulativeNumberOfPayments"),
        pydantic.Field(
            alias="MaximumCumulativeNumberOfPayments",
            description="The maximum cumulative number of all successful payment rails executions under the Consent.\nEach successful payment rails execution (related to the Consent) is added to the total cumulative number of payments for the Consent which cannot exceed the maximum value agreed with the User at the point of consent.",
        ),
    ] = None
    """
    The maximum cumulative number of all successful payment rails executions under the Consent.
    Each successful payment rails execution (related to the Consent) is added to the total cumulative number of payments for the Consent which cannot exceed the maximum value agreed with the User at the point of consent.
    """

    periodic_schedule: typing_extensions.Annotated[
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule,
        FieldMetadata(alias="PeriodicSchedule"),
        pydantic.Field(alias="PeriodicSchedule"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
