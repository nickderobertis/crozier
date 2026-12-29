

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_currency_request_exchange_rate_information_rate_type import AeCurrencyRequestExchangeRateInformationRateType


class AeCurrencyRequestExchangeRateInformation(UniversalBaseModel):
    """
    Provides details on the currency exchange rate and contract.
    """

    unit_currency: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="UnitCurrency"),
        pydantic.Field(
            alias="UnitCurrency",
            description="Currency in which the rate of exchange is expressed in a currency exchange. In the example 1GBP = xxxCUR, the unit currency is GBP.",
        ),
    ]
    """
    Currency in which the rate of exchange is expressed in a currency exchange. In the example 1GBP = xxxCUR, the unit currency is GBP.
    """

    exchange_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ExchangeRate"),
        pydantic.Field(
            alias="ExchangeRate",
            description="The factor used for conversion of an amount from one currency to another. This reflects the price at which one currency was bought with another currency.",
        ),
    ] = None
    """
    The factor used for conversion of an amount from one currency to another. This reflects the price at which one currency was bought with another currency.
    """

    rate_type: typing_extensions.Annotated[
        AeCurrencyRequestExchangeRateInformationRateType,
        FieldMetadata(alias="RateType"),
        pydantic.Field(alias="RateType", description="Specifies the type used to complete the currency exchange."),
    ]
    """
    Specifies the type used to complete the currency exchange.
    """

    contract_identification: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ContractIdentification"),
        pydantic.Field(
            alias="ContractIdentification",
            description="Unique and unambiguous reference to the foreign exchange contract agreed between the initiating party/creditor and the debtor agent.",
        ),
    ] = None
    """
    Unique and unambiguous reference to the foreign exchange contract agreed between the initiating party/creditor and the debtor agent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
