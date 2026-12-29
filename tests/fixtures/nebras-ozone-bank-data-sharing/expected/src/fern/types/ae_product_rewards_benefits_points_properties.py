

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ae_product_rewards_benefits_base_properties import AeProductRewardsBenefitsBaseProperties


class AeProductRewardsBenefitsPointsProperties(AeProductRewardsBenefitsBaseProperties):
    points_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="PointsType"),
        pydantic.Field(alias="PointsType", description="The type of Points awarded to the customer."),
    ]
    """
    The type of Points awarded to the customer.
    """

    balance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Balance"),
        pydantic.Field(alias="Balance", description="The current Points balance available to the customer."),
    ] = None
    """
    The current Points balance available to the customer.
    """

    expiry_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="ExpiryDate"),
        pydantic.Field(alias="ExpiryDate", description="The date the Points will expire if not used."),
    ] = None
    """
    The date the Points will expire if not used.
    """

    reward_basis: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="RewardBasis"),
        pydantic.Field(alias="RewardBasis", description="Details how Points can be earned by the customer."),
    ] = None
    """
    Details how Points can be earned by the customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
