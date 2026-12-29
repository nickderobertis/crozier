

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchSourceUrlDocjoinInfoDataSource(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    RAFFIA_PROXY_SERVICE = "RAFFIA_PROXY_SERVICE"
    SPORE_DUMP = "SPORE_DUMP"
    INFERRED = "INFERRED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        raffia_proxy_service: typing.Callable[[], T_Result],
        spore_dump: typing.Callable[[], T_Result],
        inferred: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchSourceUrlDocjoinInfoDataSource.UNKNOWN:
            return unknown()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoDataSource.RAFFIA_PROXY_SERVICE:
            return raffia_proxy_service()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoDataSource.SPORE_DUMP:
            return spore_dump()
        if self is ResearchScienceSearchSourceUrlDocjoinInfoDataSource.INFERRED:
            return inferred()
