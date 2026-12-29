

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .active_or_historic_currency_code1 import ActiveOrHistoricCurrencyCode1
from .ae_active_currency_and_amount_simple_type import AeActiveCurrencyAndAmountSimpleType


class ObActiveOrHistoricCurrencyAndAmount8(UniversalBaseModel):
    """
    The amount and currency code for a given payment or transaction.
    """

    amount: AeActiveCurrencyAndAmountSimpleType
    currency: ActiveOrHistoricCurrencyCode1

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
