

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_asset_backed_products_item_ownership_transfer_buyout_schedule_buyout_amount import (
    AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleBuyoutAmount,
)
from .ae_product_asset_backed_products_item_ownership_transfer_buyout_schedule_frequency import (
    AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency,
)


class AeProductAssetBackedProductsItemOwnershipTransferBuyoutSchedule(UniversalBaseModel):
    """
    Amount and currency to be paid each period by the customer to buy out the bank's share. Applies to Diminishing Musharaka Islamic finance products. Required when `Type` is `Gradual`.
    """

    frequency: typing_extensions.Annotated[
        AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency,
        FieldMetadata(alias="Frequency"),
        pydantic.Field(
            alias="Frequency",
            description="The frequency of the payments made by the customer to buy out the bank's share.",
        ),
    ]
    """
    The frequency of the payments made by the customer to buy out the bank's share.
    """

    buyout_amount: typing_extensions.Annotated[
        AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleBuyoutAmount,
        FieldMetadata(alias="BuyoutAmount"),
        pydantic.Field(alias="BuyoutAmount", description="The buyout amount the customer must pay during each period."),
    ]
    """
    The buyout amount the customer must pay during each period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
