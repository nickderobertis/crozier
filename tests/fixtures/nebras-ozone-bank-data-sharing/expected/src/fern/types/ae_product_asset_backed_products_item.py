

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_asset_backed_products_item_asset_type import AeProductAssetBackedProductsItemAssetType
from .ae_product_asset_backed_products_item_ownership_transfer import AeProductAssetBackedProductsItemOwnershipTransfer
from .ae_product_asset_backed_products_item_type import AeProductAssetBackedProductsItemType
from .ae_product_asset_backed_products_item_valuation_item import AeProductAssetBackedProductsItemValuationItem


class AeProductAssetBackedProductsItem(UniversalBaseModel):
    type: typing_extensions.Annotated[
        AeProductAssetBackedProductsItemType,
        FieldMetadata(alias="Type"),
        pydantic.Field(
            alias="Type",
            description="Defines how the financed asset is treated as security. Use `Collateral`` when the asset is owned by the customer and pledged as security. Use `OwnershipTransfer`` when the asset is owned by the bank and will be transferred to the customer under Islamic finance structures at the end of the finance.",
        ),
    ]
    """
    Defines how the financed asset is treated as security. Use `Collateral`` when the asset is owned by the customer and pledged as security. Use `OwnershipTransfer`` when the asset is owned by the bank and will be transferred to the customer under Islamic finance structures at the end of the finance.
    """

    asset_type: typing_extensions.Annotated[
        AeProductAssetBackedProductsItemAssetType,
        FieldMetadata(alias="AssetType"),
        pydantic.Field(
            alias="AssetType",
            description="Defines the specific category of collateral pledged to secure a financial product, applicable across both conventional and Islamic finance structures. This field classifies the nature of the asset or guarantee—such as real estate, salary assignment, or vehicle lien—used to mitigate credit risk and support underwriting decisions.",
        ),
    ]
    """
    Defines the specific category of collateral pledged to secure a financial product, applicable across both conventional and Islamic finance structures. This field classifies the nature of the asset or guarantee—such as real estate, salary assignment, or vehicle lien—used to mitigate credit risk and support underwriting decisions.
    """

    description: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Description"),
        pydantic.Field(
            alias="Description",
            description="Provides a free-text explanation or contextual detail about the collateral pledged to secure a  financial product. This may include asset characteristics, legal references, or contractual notes  relevant to underwriting and risk assessment.",
        ),
    ]
    """
    Provides a free-text explanation or contextual detail about the collateral pledged to secure a  financial product. This may include asset characteristics, legal references, or contractual notes  relevant to underwriting and risk assessment.
    """

    valuation: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductAssetBackedProductsItemValuationItem]],
        FieldMetadata(alias="Valuation"),
        pydantic.Field(alias="Valuation"),
    ] = None
    supplementary_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="SupplementaryInformation"),
        pydantic.Field(
            alias="SupplementaryInformation",
            description="Additional data or metadata not captured in the main fields, to provide further context.",
        ),
    ] = None
    """
    Additional data or metadata not captured in the main fields, to provide further context.
    """

    ownership_transfer: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProductsItemOwnershipTransfer],
        FieldMetadata(alias="OwnershipTransfer"),
        pydantic.Field(
            alias="OwnershipTransfer",
            description="Details on how the asset will be transferred from the LFI to the customer.",
        ),
    ] = None
    """
    Details on how the asset will be transferred from the LFI to the customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
