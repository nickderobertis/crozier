

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .referral_v1get_my_referral_stats_response_total_coins_earned import (
    ReferralV1GetMyReferralStatsResponseTotalCoinsEarned,
)
from .referral_v1get_my_referral_stats_response_total_referrals import (
    ReferralV1GetMyReferralStatsResponseTotalReferrals,
)


class ReferralV1GetMyReferralStatsResponse(UniversalBaseModel):
    """
    Response containing referral stats for the player
    """

    total_referrals: typing.Optional[ReferralV1GetMyReferralStatsResponseTotalReferrals] = None
    total_coins_earned: typing.Optional[ReferralV1GetMyReferralStatsResponseTotalCoinsEarned] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
