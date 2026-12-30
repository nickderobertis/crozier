

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_amount import AeActiveOrHistoricAmount
from .ae_active_or_historic_currency_code import AeActiveOrHistoricCurrencyCode


class AeActiveCurrencyAmount(UniversalBaseModel):
    """
    The Currency and Amount relating to the Payment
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
