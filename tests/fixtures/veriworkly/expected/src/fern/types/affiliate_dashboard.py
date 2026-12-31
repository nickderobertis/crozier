

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .affiliate_dashboard_affiliate_status import AffiliateDashboardAffiliateStatus
from .affiliate_dashboard_affiliate_tier import AffiliateDashboardAffiliateTier
from .affiliate_dashboard_referrals_item import AffiliateDashboardReferralsItem
from .affiliate_dashboard_tier_progress import AffiliateDashboardTierProgress
from .affiliate_dashboard_tiers_item import AffiliateDashboardTiersItem
from .affiliate_dashboard_wallet import AffiliateDashboardWallet


class AffiliateDashboard(UniversalBaseModel):
    affiliate_status: typing_extensions.Annotated[
        typing.Optional[AffiliateDashboardAffiliateStatus],
        FieldMetadata(alias="affiliateStatus"),
        pydantic.Field(alias="affiliateStatus"),
    ] = None
    affiliate_tier: typing_extensions.Annotated[
        typing.Optional[AffiliateDashboardAffiliateTier],
        FieldMetadata(alias="affiliateTier"),
        pydantic.Field(alias="affiliateTier"),
    ] = None
    affiliate_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="affiliateCode"), pydantic.Field(alias="affiliateCode")
    ] = None
    affiliate_enrolled_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="affiliateEnrolledAt"),
        pydantic.Field(alias="affiliateEnrolledAt"),
    ] = None
    clicks: typing.Optional[int] = None
    referrals: typing.Optional[typing.List[AffiliateDashboardReferralsItem]] = pydantic.Field(default=None)
    """
    Most recent 50 referrals (recency-limited preview). Use totalReferrals/conversions for exact counts.
    """

    total_referrals: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalReferrals"), pydantic.Field(alias="totalReferrals")
    ] = None
    conversions: typing.Optional[int] = None
    commissions: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    withdrawals: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    wallet: typing.Optional[AffiliateDashboardWallet] = None
    minimum_withdrawal_cents: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minimumWithdrawalCents"),
        pydantic.Field(alias="minimumWithdrawalCents"),
    ] = None
    tier_progress: typing_extensions.Annotated[
        typing.Optional[AffiliateDashboardTierProgress],
        FieldMetadata(alias="tierProgress"),
        pydantic.Field(alias="tierProgress"),
    ] = None
    tiers: typing.Optional[typing.List[AffiliateDashboardTiersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
