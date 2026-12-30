

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CrawlerChangerateSingleComponentDistributionType(enum.StrEnum):
    """
    The type indicates the type of the distribution.
    """

    LOG_GAMMA = "LOG_GAMMA"
    INV_GAMMA = "INV_GAMMA"
    GAMMA = "GAMMA"
    LOG_NORMAL = "LOG_NORMAL"

    def visit(
        self,
        log_gamma: typing.Callable[[], T_Result],
        inv_gamma: typing.Callable[[], T_Result],
        gamma: typing.Callable[[], T_Result],
        log_normal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CrawlerChangerateSingleComponentDistributionType.LOG_GAMMA:
            return log_gamma()
        if self is CrawlerChangerateSingleComponentDistributionType.INV_GAMMA:
            return inv_gamma()
        if self is CrawlerChangerateSingleComponentDistributionType.GAMMA:
            return gamma()
        if self is CrawlerChangerateSingleComponentDistributionType.LOG_NORMAL:
            return log_normal()
