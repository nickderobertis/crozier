

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PurchaseCalcRequestReceipt(UniversalBaseModel):
    """
    Receipt information.
    """

    total: float = pydantic.Field()
    """
    Total bill amount without discount.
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

    points: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number of points to be redeemed (maximum available number of points by default).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
