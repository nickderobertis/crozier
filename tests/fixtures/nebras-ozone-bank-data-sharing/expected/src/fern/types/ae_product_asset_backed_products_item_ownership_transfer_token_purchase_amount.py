

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .active_or_historic_currency_code1 import ActiveOrHistoricCurrencyCode1
from .ae_active_currency_and_amount_simple_type import AeActiveCurrencyAndAmountSimpleType


class AeProductAssetBackedProductsItemOwnershipTransferTokenPurchaseAmount(UniversalBaseModel):
    """
    The amount and currency to be paid by the customer to the LFI at token purchase. Required when `Type` is `TokenPurchase`.
    """

    amount: typing_extensions.Annotated[
        AeActiveCurrencyAndAmountSimpleType, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]
    currency: typing_extensions.Annotated[
        ActiveOrHistoricCurrencyCode1, FieldMetadata(alias="Currency"), pydantic.Field(alias="Currency")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
