

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0
from .ae_product_rewards_benefits_base_properties import AeProductRewardsBenefitsBaseProperties
from .ae_product_rewards_benefits_cashback_properties_frequency_paid import (
    AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid,
)


class AeProductRewardsBenefitsCashbackProperties(AeProductRewardsBenefitsBaseProperties):
    balance: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="Balance"),
        pydantic.Field(
            alias="Balance", description="The current Cashback balance available or to be paid to the customer."
        ),
    ] = None
    """
    The current Cashback balance available or to be paid to the customer.
    """

    reward_basis: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="RewardBasis"),
        pydantic.Field(alias="RewardBasis", description="Details how cashback can be earned by the customer."),
    ] = None
    """
    Details how cashback can be earned by the customer.
    """

    frequency_paid: typing_extensions.Annotated[
        typing.Optional[AeProductRewardsBenefitsCashbackPropertiesFrequencyPaid],
        FieldMetadata(alias="FrequencyPaid"),
        pydantic.Field(alias="FrequencyPaid", description="When the Cashback is paid to the customer."),
    ] = None
    """
    When the Cashback is paid to the customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
