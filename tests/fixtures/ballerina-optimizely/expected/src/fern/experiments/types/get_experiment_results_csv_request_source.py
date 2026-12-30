

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetExperimentResultsCsvRequestSource(enum.StrEnum):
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
        if self is GetExperimentResultsCsvRequestSource.CAMPAIGN:
            return campaign()
        if self is GetExperimentResultsCsvRequestSource.DIRECT:
            return direct()
        if self is GetExperimentResultsCsvRequestSource.REFERRAL:
            return referral()
        if self is GetExperimentResultsCsvRequestSource.SEARCH:
            return search()
