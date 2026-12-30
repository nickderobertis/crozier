

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .membership_tier_conditions_effective_invited_count import MembershipTierConditionsEffectiveInvitedCount
from .membership_tier_conditions_total_cash_spent import MembershipTierConditionsTotalCashSpent


class MembershipTierConditions(UniversalBaseModel):
    """
    Conditions to upgrade customer's status automatically.
    """

    total_cash_spent: typing_extensions.Annotated[
        typing.Optional[MembershipTierConditionsTotalCashSpent],
        FieldMetadata(alias="totalCashSpent"),
        pydantic.Field(
            alias="totalCashSpent", description="Upgrade status when customer reaches that amount of cash spent."
        ),
    ] = None
    """
    Upgrade status when customer reaches that amount of cash spent.
    """

    effective_invited_count: typing_extensions.Annotated[
        typing.Optional[MembershipTierConditionsEffectiveInvitedCount],
        FieldMetadata(alias="effectiveInvitedCount"),
        pydantic.Field(
            alias="effectiveInvitedCount",
            description="Upgrade to tier when customer reaches target `effectiveInvitedCount`.",
        ),
    ] = None
    """
    Upgrade to tier when customer reaches target `effectiveInvitedCount`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
