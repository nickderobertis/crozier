

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_amount import AeActiveOrHistoricAmount
from .ae_active_or_historic_currency_code import AeActiveOrHistoricCurrencyCode


class AePaymentConsumptionCumulativeValueOfPaymentsInCurrentPeriod(UniversalBaseModel):
    """
    The cumulative value of payment instructions in the current period initiated under the consent schedule, excluding instructions in a Rejected state.
    A number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217."
    """

    amount: typing_extensions.Annotated[
        AeActiveOrHistoricAmount, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]
    currency: typing_extensions.Annotated[
        AeActiveOrHistoricCurrencyCode, FieldMetadata(alias="Currency"), pydantic.Field(alias="Currency")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
