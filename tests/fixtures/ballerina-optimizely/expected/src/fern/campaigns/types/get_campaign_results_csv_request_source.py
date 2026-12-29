

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCampaignResultsCsvRequestSource(enum.StrEnum):
    CAMPAIGN = "campaign"
    DIRECT = "direct"
    REFERRAL = "referral"
    SEARCH = "search"

    def visit(
        self,
        campaign: typing.Callable[[], T_Result],
        direct: typing.Callable[[], T_Result],
        referral: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetCampaignResultsCsvRequestSource.CAMPAIGN:
            return campaign()
        if self is GetCampaignResultsCsvRequestSource.DIRECT:
            return direct()
        if self is GetCampaignResultsCsvRequestSource.REFERRAL:
            return referral()
        if self is GetCampaignResultsCsvRequestSource.SEARCH:
            return search()
