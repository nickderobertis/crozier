

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualitySitemapScoringSignalsAnnotationsItem(enum.StrEnum):
    UNSET = "UNSET"
    LOW_RELATIVE_CONFIDENCE_IMPRESSIONS = "LOW_RELATIVE_CONFIDENCE_IMPRESSIONS"

    def visit(
        self, unset: typing.Callable[[], T_Result], low_relative_confidence_impressions: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is QualitySitemapScoringSignalsAnnotationsItem.UNSET:
            return unset()
        if self is QualitySitemapScoringSignalsAnnotationsItem.LOW_RELATIVE_CONFIDENCE_IMPRESSIONS:
            return low_relative_confidence_impressions()
