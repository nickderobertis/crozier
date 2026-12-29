

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetExperimentTimeseriesRequestSource(enum.StrEnum):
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
        if self is GetExperimentTimeseriesRequestSource.CAMPAIGN:
            return campaign()
        if self is GetExperimentTimeseriesRequestSource.DIRECT:
            return direct()
        if self is GetExperimentTimeseriesRequestSource.REFERRAL:
            return referral()
        if self is GetExperimentTimeseriesRequestSource.SEARCH:
            return search()
