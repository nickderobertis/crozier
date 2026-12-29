

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0


class AeProductAssetBackedProductsItemValuationItem(UniversalBaseModel):
    date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="Date"),
        pydantic.Field(alias="Date", description="Date of the valuation."),
    ] = None
    """
    Date of the valuation.
    """

    amount: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="Amount"),
        pydantic.Field(alias="Amount"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
