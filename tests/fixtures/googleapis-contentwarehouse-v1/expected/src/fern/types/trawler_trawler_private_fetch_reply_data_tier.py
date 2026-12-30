

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerTrawlerPrivateFetchReplyDataTier(enum.StrEnum):
    """
    Service tier info will be used in traffic grapher for ploting per tier graph.
    """

    SERVICE_TIER_UNKNOWN = "SERVICE_TIER_UNKNOWN"
    SERVICE_TIER_TRAWLER = "SERVICE_TIER_TRAWLER"
    SERVICE_TIER_HARPOON = "SERVICE_TIER_HARPOON"
    SERVICE_TIER_PARTNER = "SERVICE_TIER_PARTNER"

    def visit(
        self,
        service_tier_unknown: typing.Callable[[], T_Result],
        service_tier_trawler: typing.Callable[[], T_Result],
        service_tier_harpoon: typing.Callable[[], T_Result],
        service_tier_partner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerTrawlerPrivateFetchReplyDataTier.SERVICE_TIER_UNKNOWN:
            return service_tier_unknown()
        if self is TrawlerTrawlerPrivateFetchReplyDataTier.SERVICE_TIER_TRAWLER:
            return service_tier_trawler()
        if self is TrawlerTrawlerPrivateFetchReplyDataTier.SERVICE_TIER_HARPOON:
            return service_tier_harpoon()
        if self is TrawlerTrawlerPrivateFetchReplyDataTier.SERVICE_TIER_PARTNER:
            return service_tier_partner()
