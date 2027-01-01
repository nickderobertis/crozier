

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency_code import CurrencyCode


class ExchangeRate(UniversalBaseModel):
    """
    The exchange rate that determines the amount to convert from one currency to another currency.
    """

    source_currency: typing.Optional[CurrencyCode] = None
    target_currency: typing.Optional[CurrencyCode] = None
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The target currency amount. Equivalent to one unit of the source currency. Formatted as integer or decimal value with one to 15 digits to the right of the decimal point.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
