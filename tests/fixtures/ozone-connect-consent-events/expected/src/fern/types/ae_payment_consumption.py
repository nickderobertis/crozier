

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_payment_consumption_cumulative_value_of_payments import AePaymentConsumptionCumulativeValueOfPayments
from .ae_payment_consumption_cumulative_value_of_payments_in_current_period import (
    AePaymentConsumptionCumulativeValueOfPaymentsInCurrentPeriod,
)


class AePaymentConsumption(UniversalBaseModel):
    """
    Data to track the consumption of Payments in relation to an authorized Consent Schedule
    """

    cumulative_number_of_payments: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="CumulativeNumberOfPayments"),
        pydantic.Field(
            alias="CumulativeNumberOfPayments",
            description="The cumulative number of payment instructions initiated under the consent schedule, excluding instructions in a Rejected state.",
        ),
    ]
    """
    The cumulative number of payment instructions initiated under the consent schedule, excluding instructions in a Rejected state.
    """

    cumulative_value_of_payments: typing_extensions.Annotated[
        AePaymentConsumptionCumulativeValueOfPayments,
        FieldMetadata(alias="CumulativeValueOfPayments"),
        pydantic.Field(
            alias="CumulativeValueOfPayments",
            description='The cumulative value of payment instructions initiated under the consent schedule, excluding instructions in a Rejected state.\nA number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217."',
        ),
    ]
    """
    The cumulative value of payment instructions initiated under the consent schedule, excluding instructions in a Rejected state.
    A number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217."
    """

    cumulative_number_of_payments_in_current_period: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="CumulativeNumberOfPaymentsInCurrentPeriod"),
        pydantic.Field(
            alias="CumulativeNumberOfPaymentsInCurrentPeriod",
            description="The cumulative number of payment instructions in the current period initiated under the consent schedule, excluding instructions in a Rejected state.",
        ),
    ] = None
    """
    The cumulative number of payment instructions in the current period initiated under the consent schedule, excluding instructions in a Rejected state.
    """

    cumulative_value_of_payments_in_current_period: typing_extensions.Annotated[
        typing.Optional[AePaymentConsumptionCumulativeValueOfPaymentsInCurrentPeriod],
        FieldMetadata(alias="CumulativeValueOfPaymentsInCurrentPeriod"),
        pydantic.Field(
            alias="CumulativeValueOfPaymentsInCurrentPeriod",
            description='The cumulative value of payment instructions in the current period initiated under the consent schedule, excluding instructions in a Rejected state.\nA number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217."',
        ),
    ] = None
    """
    The cumulative value of payment instructions in the current period initiated under the consent schedule, excluding instructions in a Rejected state.
    A number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217."
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
