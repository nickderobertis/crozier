

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCampaignResultsRequestSource(enum.StrEnum):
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
        if self is GetCampaignResultsRequestSource.CAMPAIGN:
            return campaign()
        if self is GetCampaignResultsRequestSource.DIRECT:
            return direct()
        if self is GetCampaignResultsRequestSource.REFERRAL:
            return referral()
        if self is GetCampaignResultsRequestSource.SEARCH:
            return search()
