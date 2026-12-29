

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_asset_backed_products_item_ownership_transfer_sale_agreement_execution import (
    AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementExecution,
)
from .ae_product_asset_backed_products_item_ownership_transfer_sale_agreement_price import (
    AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementPrice,
)


class AeProductAssetBackedProductsItemOwnershipTransferSaleAgreement(UniversalBaseModel):
    """
    Confirm the details of the sale contract to be executed after lease completion. Required when `Type` is `SeparateSaleContract`.
    """

    required: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="Required"),
        pydantic.Field(
            alias="Required",
            description="Boolean indicator to confirm whether a formal sale agreement is required for ownership transfer.",
        ),
    ]
    """
    Boolean indicator to confirm whether a formal sale agreement is required for ownership transfer.
    """

    execution: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementExecution],
        FieldMetadata(alias="Execution"),
        pydantic.Field(alias="Execution", description="Specifies when the sale contract is executed."),
    ] = None
    """
    Specifies when the sale contract is executed.
    """

    price: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementPrice],
        FieldMetadata(alias="Price"),
        pydantic.Field(
            alias="Price",
            description="Represents the nominal or token purchase price agreed for the final transfer of the property.",
        ),
    ] = None
    """
    Represents the nominal or token purchase price agreed for the final transfer of the property.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
