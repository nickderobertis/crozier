

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_exchange_rate_information_rate_type import AeExchangeRateInformationRateType


class AeExchangeRateInformation(UniversalBaseModel):
    """
    Further detailed information on the exchange rate that has been used in the payment transaction.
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
        float,
        FieldMetadata(alias="ExchangeRate"),
        pydantic.Field(
            alias="ExchangeRate",
            description="The factor used for conversion of an amount from one currency to another. This reflects the price at which one currency was bought with another currency.",
        ),
    ]
    """
    The factor used for conversion of an amount from one currency to another. This reflects the price at which one currency was bought with another currency.
    """

    rate_type: typing_extensions.Annotated[
        AeExchangeRateInformationRateType,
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

    expiration_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="ExpirationDateTime"),
        pydantic.Field(
            alias="ExpirationDateTime",
            description="Specified date and time the exchange rate agreement will expire.All dates in the JSON payloads are represented in ISO 8601 date-time format. \nAll date-time fields in responses must include the timezone. An example is below:\n2017-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    Specified date and time the exchange rate agreement will expire.All dates in the JSON payloads are represented in ISO 8601 date-time format. 
    All date-time fields in responses must include the timezone. An example is below:
    2017-04-05T10:43:07+00:00
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
