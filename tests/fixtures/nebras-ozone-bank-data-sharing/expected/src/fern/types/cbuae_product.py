

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_asset_backed_products import AeProductAssetBackedProducts
from .ae_product_charges import AeProductCharges
from .ae_product_deposit_rates import AeProductDepositRates
from .ae_product_rewards_benefits_properties import AeProductRewardsBenefitsProperties
from .cbuae_product_finance_rates import CbuaeProductFinanceRates
from .cbuae_product_sharia_structure import CbuaeProductShariaStructure
from .cbuae_product_tenor import CbuaeProductTenor


class CbuaeProduct(UniversalBaseModel):
    """
    A descriptor for an product.
    This is a composite object that may be expanded in the future to support
    additional account types for new API standards and product types.
    """

    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="AccountId"),
        pydantic.Field(
            alias="AccountId",
            description="A unique and immutable identifier produced by the financial institution to identify the account resource.",
        ),
    ]
    """
    A unique and immutable identifier produced by the financial institution to identify the account resource.
    """

    sharia_structure: typing_extensions.Annotated[
        typing.Optional[CbuaeProductShariaStructure],
        FieldMetadata(alias="ShariaStructure"),
        pydantic.Field(
            alias="ShariaStructure",
            description="Provides the Islamic finance contract or structure type applied to a product when it has been confirmed as Sharia-compliant.",
        ),
    ] = None
    """
    Provides the Islamic finance contract or structure type applied to a product when it has been confirmed as Sharia-compliant.
    """

    charges: typing_extensions.Annotated[
        typing.Optional[AeProductCharges], FieldMetadata(alias="Charges"), pydantic.Field(alias="Charges")
    ] = None
    finance_rates: typing_extensions.Annotated[
        typing.Optional[CbuaeProductFinanceRates],
        FieldMetadata(alias="FinanceRates"),
        pydantic.Field(alias="FinanceRates"),
    ] = None
    deposit_rates: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRates],
        FieldMetadata(alias="DepositRates"),
        pydantic.Field(alias="DepositRates"),
    ] = None
    is_secured: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsSecured"),
        pydantic.Field(alias="IsSecured", description="Indicates if the product is secured by collateral."),
    ] = None
    """
    Indicates if the product is secured by collateral.
    """

    is_salary_transfer_required: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="IsSalaryTransferRequired"),
        pydantic.Field(
            alias="IsSalaryTransferRequired",
            description="Indicates whether salary transfer is required as part of the product eligibility or approval conditions. Common for salary-assigned lending products.",
        ),
    ] = None
    """
    Indicates whether salary transfer is required as part of the product eligibility or approval conditions. Common for salary-assigned lending products.
    """

    tenor: typing_extensions.Annotated[
        typing.Optional[CbuaeProductTenor],
        FieldMetadata(alias="Tenor"),
        pydantic.Field(alias="Tenor", description="Product tenor"),
    ] = None
    """
    Product tenor
    """

    asset_backed: typing_extensions.Annotated[
        typing.Optional[AeProductAssetBackedProducts],
        FieldMetadata(alias="AssetBacked"),
        pydantic.Field(alias="AssetBacked"),
    ] = None
    rewards_benefits: typing_extensions.Annotated[
        typing.Optional[AeProductRewardsBenefitsProperties],
        FieldMetadata(alias="RewardsBenefits"),
        pydantic.Field(alias="RewardsBenefits"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
