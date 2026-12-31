

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .membership_tier_conditions import MembershipTierConditions


class MembershipTier(UniversalBaseModel):
    """
    Status settings.
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status UID.
    """

    name: str = pydantic.Field()
    """
    Status name.
    """

    rate: float = pydantic.Field()
    """
    Status rate.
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

    conditions: typing.Optional[MembershipTierConditions] = pydantic.Field(default=None)
    """
    Conditions to upgrade customer's status automatically.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
