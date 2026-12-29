

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8
from .t_currency import TCurrency


class CurrencyExchange(UniversalBaseModel):
    """
    Set of elements used to provide details on the currency exchange.
    """

    source_currency: typing_extensions.Annotated[
        TCurrency, FieldMetadata(alias="sourceCurrency"), pydantic.Field(alias="sourceCurrency")
    ]
    target_currency: typing_extensions.Annotated[
        TCurrency, FieldMetadata(alias="targetCurrency"), pydantic.Field(alias="targetCurrency")
    ]
    unit_currency: typing_extensions.Annotated[
        TCurrency, FieldMetadata(alias="unitCurrency"), pydantic.Field(alias="unitCurrency")
    ]
    exchange_rate: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="exchangeRate"),
        pydantic.Field(
            alias="exchangeRate",
            description="Factor used to convert an amount from one currency into another. This reflects the price at which one currency was bought with another currency.\nUsage: ExchangeRate expresses the ratio between UnitCurrency and QuotedCurrency (ExchangeRate = UnitCurrency/QuotedCurrency).",
        ),
    ]
    """
    Factor used to convert an amount from one currency into another. This reflects the price at which one currency was bought with another currency.
    Usage: ExchangeRate expresses the ratio between UnitCurrency and QuotedCurrency (ExchangeRate = UnitCurrency/QuotedCurrency).
    """

    contract_identification: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contractIdentification"),
        pydantic.Field(
            alias="contractIdentification",
            description="Unique identification to unambiguously identify the foreign exchange contract.",
        ),
    ] = None
    """
    Unique identification to unambiguously identify the foreign exchange contract.
    """

    quotation_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="quotationDate"),
        pydantic.Field(
            alias="quotationDate",
            description="Date and time at which an exchange rate is quoted.All dates in the JSON payloads are represented in ISO 8601 date-time format.\nAll date-time fields in responses must include the timezone. An example is below:\n2017-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    Date and time at which an exchange rate is quoted.All dates in the JSON payloads are represented in ISO 8601 date-time format.
    All date-time fields in responses must include the timezone. An example is below:
    2017-04-05T10:43:07+00:00
    """

    instructed_amount: typing_extensions.Annotated[
        ObActiveOrHistoricCurrencyAndAmount8,
        FieldMetadata(alias="instructedAmount"),
        pydantic.Field(alias="instructedAmount"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
