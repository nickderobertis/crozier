

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .big_int_string import BigIntString
from .bps import Bps
from .coupon_payments import CouponPayments


class BondCoupon(UniversalBaseModel):
    """
    Coupon configuration and payment progress
    """

    duration: typing.Optional[BigIntString] = None
    duration_years: typing_extensions.Annotated[
        typing.Optional[BigIntString], FieldMetadata(alias="durationYears"), pydantic.Field(alias="durationYears")
    ] = None
    rate_bps: typing_extensions.Annotated[
        typing.Optional[Bps], FieldMetadata(alias="rateBps"), pydantic.Field(alias="rateBps")
    ] = None
    last_payment_at: typing_extensions.Annotated[
        typing.Optional[BigIntString],
        FieldMetadata(alias="lastPaymentAt"),
        pydantic.Field(
            alias="lastPaymentAt",
            description="Timestamp of the most recent coupon baseline. The projection initialises this to the finalise/issuance timestamp, so until the first payout it is the issuance date.",
        ),
    ] = None
    """
    Timestamp of the most recent coupon baseline. The projection initialises this to the finalise/issuance timestamp, so until the first payout it is the issuance date.
    """

    next_payment_due: typing_extensions.Annotated[
        typing.Optional[BigIntString], FieldMetadata(alias="nextPaymentDue"), pydantic.Field(alias="nextPaymentDue")
    ] = None
    payable: bool = pydantic.Field()
    """
    True when the projection checkpoint timestamp has reached the next payment and payments remain.
    """

    payments: CouponPayments

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
