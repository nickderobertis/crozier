

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VariantResultsLevel(enum.StrEnum):
    """
    The level of entity that this variant represents
    """

    VARIATION = "variation"
    EXPERIMENT = "experiment"
    CAMPAIGN = "campaign"

    def visit(
        self,
        variation: typing.Callable[[], T_Result],
        experiment: typing.Callable[[], T_Result],
        campaign: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VariantResultsLevel.VARIATION:
            return variation()
        if self is VariantResultsLevel.EXPERIMENT:
            return experiment()
        if self is VariantResultsLevel.CAMPAIGN:
            return campaign()
