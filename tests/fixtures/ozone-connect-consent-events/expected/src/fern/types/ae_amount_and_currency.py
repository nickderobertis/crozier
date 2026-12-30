

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .amount import Amount
from .currency_code import CurrencyCode


class AeAmountAndCurrency(UniversalBaseModel):
    """
    The Currency and Amount relating to the Payment
    """

    currency: typing_extensions.Annotated[
        CurrencyCode, FieldMetadata(alias="Currency"), pydantic.Field(alias="Currency")
    ]
    amount: typing_extensions.Annotated[Amount, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
