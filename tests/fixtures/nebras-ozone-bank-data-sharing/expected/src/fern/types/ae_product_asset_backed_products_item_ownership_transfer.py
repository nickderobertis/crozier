

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_asset_backed_products_item_ownership_transfer_buyout_schedule import (
    AeProductAssetBackedProductsItemOwnershipTransferBuyoutSchedule,
)
from .ae_product_asset_backed_products_item_ownership_transfer_method import (
    AeProductAssetBackedProductsItemOwnershipTransferMethod,
)
from .ae_product_asset_backed_products_item_ownership_transfer_sale_agreement import (
    AeProductAssetBackedProductsItemOwnershipTransferSaleAgreement,
)
from .ae_product_asset_backed_products_item_ownership_transfer_token_purchase_amount import (
    AeProductAssetBackedProductsItemOwnershipTransferTokenPurchaseAmount,
)
from .ae_product_asset_backed_products_item_ownership_transfer_transfer_conditions_item import (
    AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem,
)
from .ae_product_asset_backed_products_item_ownership_transfer_type import (
    AeProductAssetBackedProductsItemOwnershipTransferType,
)


class AeProductAssetBackedProductsItemOwnershipTransfer(UniversalBaseModel):
    """
    Details on how the asset will be transferred from the LFI to the customer.
    """

    transfer_of_ownership_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="TransferOfOwnershipDate"),
        pydantic.Field(
            alias="TransferOfOwnershipDate",
            description="Expected date when ownership will be transferred to the customer",
        ),
    ] = None
    """
    Expected date when ownership will be transferred to the customer
    """

    type: typing_extensions.Annotated[
        AeProductAssetBackedProductsItemOwnershipTransferType,
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="Method of ownership transfer."),
    ]
    """
    Method of ownership transfer.
    """

    method: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransferMethod],
        FieldMetadata(alias="Method"),
        pydantic.Field(alias="Method", description="The event that triggers the ownership transfer event."),
    ] = None
    """
    The event that triggers the ownership transfer event.
    """

    token_purchase_amount: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransferTokenPurchaseAmount],
        FieldMetadata(alias="TokenPurchaseAmount"),
        pydantic.Field(
            alias="TokenPurchaseAmount",
            description="The amount and currency to be paid by the customer to the LFI at token purchase. Required when `Type` is `TokenPurchase`.",
        ),
    ] = None
    """
    The amount and currency to be paid by the customer to the LFI at token purchase. Required when `Type` is `TokenPurchase`.
    """

    buyout_schedule: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransferBuyoutSchedule],
        FieldMetadata(alias="BuyoutSchedule"),
        pydantic.Field(
            alias="BuyoutSchedule",
            description="Amount and currency to be paid each period by the customer to buy out the bank's share. Applies to Diminishing Musharaka Islamic finance products. Required when `Type` is `Gradual`.",
        ),
    ] = None
    """
    Amount and currency to be paid each period by the customer to buy out the bank's share. Applies to Diminishing Musharaka Islamic finance products. Required when `Type` is `Gradual`.
    """

    sale_agreement: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransferSaleAgreement],
        FieldMetadata(alias="SaleAgreement"),
        pydantic.Field(
            alias="SaleAgreement",
            description="Confirm the details of the sale contract to be executed after lease completion. Required when `Type` is `SeparateSaleContract`.",
        ),
    ] = None
    """
    Confirm the details of the sale contract to be executed after lease completion. Required when `Type` is `SeparateSaleContract`.
    """

    transfer_conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem]],
        FieldMetadata(alias="TransferConditions"),
        pydantic.Field(
            alias="TransferConditions",
            description="Conditions that must be met before ownership can be transferred to the customer. The following\nvalues are allowed:\n\n* `AllLeasePaymentsCompleted``:  All lease obligations must be fulfilled before the sale contract \n  is executed.\n\n* `CustomerRequestRequired`: The customer must formally request the transfer of ownership via a \n  gift after completing all lease payments.  Applicable when the `Type` is `Gift`.\n\n* `SaleAgreementExecuted`: A separate sale agreement must be formally executed between the bank \n  and the customer to transfer ownership at the end of the lease term.  Applicable when the \n  `Type` is `TokenPurchase`.\n\n* `AllBuyoutsCompleted`:  Included when the customer has purchased all the banks shares in the \n  property.  Applicable when the `Type` is `Gradual`.\n\n* `IndependentSaleContractSigned`: A separate sale agreement must be signed before the legal \n  transfer of ownership can be completed.  Applicable when the `Type` is `SeparateSaleContract`.",
        ),
    ] = None
    """
    Conditions that must be met before ownership can be transferred to the customer. The following
    values are allowed:
    
    * `AllLeasePaymentsCompleted``:  All lease obligations must be fulfilled before the sale contract 
      is executed.
    
    * `CustomerRequestRequired`: The customer must formally request the transfer of ownership via a 
      gift after completing all lease payments.  Applicable when the `Type` is `Gift`.
    
    * `SaleAgreementExecuted`: A separate sale agreement must be formally executed between the bank 
      and the customer to transfer ownership at the end of the lease term.  Applicable when the 
      `Type` is `TokenPurchase`.
    
    * `AllBuyoutsCompleted`:  Included when the customer has purchased all the banks shares in the 
      property.  Applicable when the `Type` is `Gradual`.
    
    * `IndependentSaleContractSigned`: A separate sale agreement must be signed before the legal 
      transfer of ownership can be completed.  Applicable when the `Type` is `SeparateSaleContract`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
