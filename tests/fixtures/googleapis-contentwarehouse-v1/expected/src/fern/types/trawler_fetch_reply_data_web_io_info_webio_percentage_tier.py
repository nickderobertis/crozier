

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataWebIoInfoWebioPercentageTier(enum.StrEnum):
    WEBIO_TIER1 = "WEBIO_TIER_1"
    WEBIO_TIER2 = "WEBIO_TIER_2"
    WEBIO_TIER3 = "WEBIO_TIER_3"
    WEBIO_TIER4 = "WEBIO_TIER_4"
    WEBIO_NUM_TIERS = "WEBIO_NUM_TIERS"

    def visit(
        self,
        webio_tier1: typing.Callable[[], T_Result],
        webio_tier2: typing.Callable[[], T_Result],
        webio_tier3: typing.Callable[[], T_Result],
        webio_tier4: typing.Callable[[], T_Result],
        webio_num_tiers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataWebIoInfoWebioPercentageTier.WEBIO_TIER1:
            return webio_tier1()
        if self is TrawlerFetchReplyDataWebIoInfoWebioPercentageTier.WEBIO_TIER2:
            return webio_tier2()
        if self is TrawlerFetchReplyDataWebIoInfoWebioPercentageTier.WEBIO_TIER3:
            return webio_tier3()
        if self is TrawlerFetchReplyDataWebIoInfoWebioPercentageTier.WEBIO_TIER4:
            return webio_tier4()
        if self is TrawlerFetchReplyDataWebIoInfoWebioPercentageTier.WEBIO_NUM_TIERS:
            return webio_num_tiers()
