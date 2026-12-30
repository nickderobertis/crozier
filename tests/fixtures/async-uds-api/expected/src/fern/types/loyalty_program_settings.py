

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .membership_tier import MembershipTier


class LoyaltyProgramSettings(UniversalBaseModel):
    """
    General [loyalty program settings](https://admin.uds.app/admin/options/loyalty-program/bonus) of the company.
    """

    base_membership_tier: typing_extensions.Annotated[
        MembershipTier, FieldMetadata(alias="baseMembershipTier"), pydantic.Field(alias="baseMembershipTier")
    ]
    membership_tiers: typing_extensions.Annotated[
        typing.List[MembershipTier],
        FieldMetadata(alias="membershipTiers"),
        pydantic.Field(alias="membershipTiers", description="Status settings."),
    ]
    """
    Status settings.
    """

    referral_cashback_rates: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="referralCashbackRates"),
        pydantic.Field(
            alias="referralCashbackRates", description="Referral cashback rates (3 levels as a percentage)."
        ),
    ]
    """
    Referral cashback rates (3 levels as a percentage).
    """

    cashier_award: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cashierAward"),
        pydantic.Field(alias="cashierAward", description="Cashier’s reward rate for the performed transaction."),
    ] = None
    """
    Cashier’s reward rate for the performed transaction.
    """

    referral_reward: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="referralReward"),
        pydantic.Field(alias="referralReward", description="Customer’s reward for an effective recommendation."),
    ] = None
    """
    Customer’s reward for an effective recommendation.
    """

    receipt_limit: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="receiptLimit"),
        pydantic.Field(
            alias="receiptLimit", description="Maximum transaction amount that can be made through UDS Cashier."
        ),
    ] = None
    """
    Maximum transaction amount that can be made through UDS Cashier.
    """

    defer_points_for_days: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deferPointsForDays"),
        pydantic.Field(alias="deferPointsForDays", description="Term (in days) to accrue deferred points."),
    ] = None
    """
    Term (in days) to accrue deferred points.
    """

    first_purchase_points: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="firstPurchasePoints"),
        pydantic.Field(alias="firstPurchasePoints", description="Number of points for the first purchase"),
    ] = None
    """
    Number of points for the first purchase
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
