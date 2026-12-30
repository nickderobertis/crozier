

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .purchase_calc_extras import PurchaseCalcExtras


class PurchaseCalc(UniversalBaseModel):
    """
    Operation information.
    """

    max_points: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxPoints"),
        pydantic.Field(alias="maxPoints", description="Maximum number of points available."),
    ] = None
    """
    Maximum number of points available.
    """

    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    Total bill (in currency units).
    """

    skip_loyalty_total: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="skipLoyaltyTotal"),
        pydantic.Field(
            alias="skipLoyaltyTotal",
            description="A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).",
        ),
    ] = None
    """
    A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).
    """

    unredeemable_total: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unredeemableTotal"),
        pydantic.Field(alias="unredeemableTotal", description="A part of total that cannot be redeemed with points."),
    ] = None
    """
    A part of total that cannot be redeemed with points.
    """

    discount_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="discountAmount"),
        pydantic.Field(alias="discountAmount", description="Discount amount (in currency units)."),
    ] = None
    """
    Discount amount (in currency units).
    """

    discount_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="discountPercent"),
        pydantic.Field(alias="discountPercent", description="Discount rate (as a percentage)."),
    ] = None
    """
    Discount rate (as a percentage).
    """

    points: typing.Optional[float] = pydantic.Field(default=None)
    """
    Payable points.
    """

    points_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pointsPercent"),
        pydantic.Field(alias="pointsPercent", description="Discount rate due to points (as a percentage)."),
    ] = None
    """
    Discount rate due to points (as a percentage).
    """

    net_discount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="netDiscount"),
        pydantic.Field(alias="netDiscount", description="Total discount amount (in currency unit)."),
    ] = None
    """
    Total discount amount (in currency unit).
    """

    net_discount_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="netDiscountPercent"),
        pydantic.Field(
            alias="netDiscountPercent", description="Total discount rate (as a percentage of the total bill)."
        ),
    ] = None
    """
    Total discount rate (as a percentage of the total bill).
    """

    certificate_points: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="certificatePoints"),
        pydantic.Field(alias="certificatePoints", description="Number of deducted certificate points."),
    ] = None
    """
    Number of deducted certificate points.
    """

    cash: typing.Optional[float] = pydantic.Field(default=None)
    """
    Payable amount (in currency units).
    """

    cash_total: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cashTotal"),
        pydantic.Field(
            alias="cashTotal", description="The total amount to be paid including extras (delivery), in currency units."
        ),
    ] = None
    """
    The total amount to be paid including extras (delivery), in currency units.
    """

    cash_back: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cashBack"),
        pydantic.Field(
            alias="cashBack",
            description="Reward (cashback) that will be accrued after transaction completion (in points).",
        ),
    ] = None
    """
    Reward (cashback) that will be accrued after transaction completion (in points).
    """

    extras: typing.Optional[PurchaseCalcExtras] = pydantic.Field(default=None)
    """
    Additional payments will not be taken into account by the loyalty program.
    """

    max_scores_discount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxScoresDiscount"),
        pydantic.Field(
            alias="maxScoresDiscount", description="Maximum discount (as a percentage) allowed for redeeming points."
        ),
    ] = None
    """
    Maximum discount (as a percentage) allowed for redeeming points.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
