

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_finance_rate_properties_tiers_item_application_method import (
    AeProductFinanceRatePropertiesTiersItemApplicationMethod,
)
from .ae_product_finance_rate_properties_tiers_item_balance_tier_details_item import (
    AeProductFinanceRatePropertiesTiersItemBalanceTierDetailsItem,
)
from .ae_product_finance_rate_properties_tiers_item_ltv_tier_details_item import (
    AeProductFinanceRatePropertiesTiersItemLtvTierDetailsItem,
)
from .ae_product_finance_rate_properties_tiers_item_rate_range import AeProductFinanceRatePropertiesTiersItemRateRange
from .ae_product_finance_rate_properties_tiers_item_unit import AeProductFinanceRatePropertiesTiersItemUnit


class AeProductFinanceRatePropertiesTiersItem(UniversalBaseModel):
    """
    The tier of the finance profit rate product.
    """

    name: typing_extensions.Annotated[
        str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name", description="The name of the tier.")
    ]
    """
    The name of the tier.
    """

    unit: typing_extensions.Annotated[
        AeProductFinanceRatePropertiesTiersItemUnit,
        FieldMetadata(alias="Unit"),
        pydantic.Field(alias="Unit", description="The unit of the tier."),
    ]
    """
    The unit of the tier.
    """

    application_method: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesTiersItemApplicationMethod],
        FieldMetadata(alias="ApplicationMethod"),
        pydantic.Field(
            alias="ApplicationMethod",
            description="Specifies whether the tier rate is applied only to the balance within the defined balance band or to the customers entire balance once that tier level is reached.",
        ),
    ] = None
    """
    Specifies whether the tier rate is applied only to the balance within the defined balance band or to the customers entire balance once that tier level is reached.
    """

    balance_tier_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItemBalanceTierDetailsItem]],
        FieldMetadata(alias="BalanceTierDetails"),
        pydantic.Field(
            alias="BalanceTierDetails",
            description="Required when `Unit` is set to `Balance`. Describes balance tier range values.",
        ),
    ] = None
    """
    Required when `Unit` is set to `Balance`. Describes balance tier range values.
    """

    ltv_tier_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItemLtvTierDetailsItem]],
        FieldMetadata(alias="LTVTierDetails"),
        pydantic.Field(
            alias="LTVTierDetails",
            description="Required when `Unit` is set to `LTV`. Defines the interest rate or profit rate applicable to each Loan-to-Value (LTV) range where different rates apply.",
        ),
    ] = None
    """
    Required when `Unit` is set to `LTV`. Defines the interest rate or profit rate applicable to each Loan-to-Value (LTV) range where different rates apply.
    """

    rate_range: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesTiersItemRateRange],
        FieldMetadata(alias="RateRange"),
        pydantic.Field(
            alias="RateRange",
            description="Required when `Unit` is set to `Rate`. Defines the minimum and maximum interest rate or profit rate range that a customer may be eligibility for, depending on factors such as their credit score, income, etc.",
        ),
    ] = None
    """
    Required when `Unit` is set to `Rate`. Defines the minimum and maximum interest rate or profit rate range that a customer may be eligibility for, depending on factors such as their credit score, income, etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
