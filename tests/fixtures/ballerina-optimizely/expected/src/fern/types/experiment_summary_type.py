

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentSummaryType(enum.StrEnum):
    """
    Type of the entity.
    """

    EXPERIMENT = "experiment"
    CAMPAIGN = "campaign"

    def visit(self, experiment: typing.Callable[[], T_Result], campaign: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExperimentSummaryType.EXPERIMENT:
            return experiment()
        if self is ExperimentSummaryType.CAMPAIGN:
            return campaign()
