

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .company_settings_base_discount_policy import CompanySettingsBaseDiscountPolicy
from .loyalty_program_settings import LoyaltyProgramSettings


class CompanySettings(UniversalBaseModel):
    """
    Company settings.
    """

    id: int = pydantic.Field()
    """
    Company ID.
    """

    name: str = pydantic.Field()
    """
    Company name.
    """

    promo_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="promoCode"),
        pydantic.Field(alias="promoCode", description="Company promo code for customers to join."),
    ]
    """
    Company promo code for customers to join.
    """

    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    Currency in ISO-4217 format.
    """

    base_discount_policy: typing_extensions.Annotated[
        CompanySettingsBaseDiscountPolicy,
        FieldMetadata(alias="baseDiscountPolicy"),
        pydantic.Field(
            alias="baseDiscountPolicy",
            description="Defines loyalty program type: \n* `APPLY_DISCOUNT` — apply a discount to an order; \n* `CHARGE_SCORES` — customer will receive points award (cashback).",
        ),
    ]
    """
    Defines loyalty program type: 
    * `APPLY_DISCOUNT` — apply a discount to an order; 
    * `CHARGE_SCORES` — customer will receive points award (cashback).
    """

    loyalty_program_settings: typing_extensions.Annotated[
        typing.Optional[LoyaltyProgramSettings],
        FieldMetadata(alias="loyaltyProgramSettings"),
        pydantic.Field(alias="loyaltyProgramSettings"),
    ] = None
    purchase_by_phone: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="purchaseByPhone"),
        pydantic.Field(alias="purchaseByPhone", description="Permission to make purchases by phone number."),
    ]
    """
    Permission to make purchases by phone number.
    """

    use_points_by_phone: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="usePointsByPhone"),
        pydantic.Field(alias="usePointsByPhone", description="Permission to spend points purchases by phone number."),
    ]
    """
    Permission to spend points purchases by phone number.
    """

    write_invoice: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="writeInvoice"),
        pydantic.Field(
            alias="writeInvoice",
            description="Necessity to indicate a bill number when performing transactions through UDS Cashier.",
        ),
    ]
    """
    Necessity to indicate a bill number when performing transactions through UDS Cashier.
    """

    slug: str = pydantic.Field()
    """
    The domain name that appears in the link to your company's web page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
