

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ae_product_rewards_benefits_base_properties import AeProductRewardsBenefitsBaseProperties


class AeProductRewardsBenefitsComplimentaryServicesProperties(AeProductRewardsBenefitsBaseProperties):
    reward_basis: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="RewardBasis"),
        pydantic.Field(
            alias="RewardBasis", description="Information on the reward or benefit available to the customer."
        ),
    ]
    """
    Information on the reward or benefit available to the customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
