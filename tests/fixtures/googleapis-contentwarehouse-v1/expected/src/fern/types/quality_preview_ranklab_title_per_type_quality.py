

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityPreviewRanklabTitlePerTypeQuality(enum.StrEnum):
    """
    How good or bad this title is as a `data_source_type` title type.
    """

    UNKNOWN_QUALITY = "UNKNOWN_QUALITY"
    VERY_GOOD = "VERY_GOOD"
    GOOD = "GOOD"
    NORMAL = "NORMAL"
    BAD = "BAD"

    def visit(
        self,
        unknown_quality: typing.Callable[[], T_Result],
        very_good: typing.Callable[[], T_Result],
        good: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        bad: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityPreviewRanklabTitlePerTypeQuality.UNKNOWN_QUALITY:
            return unknown_quality()
        if self is QualityPreviewRanklabTitlePerTypeQuality.VERY_GOOD:
            return very_good()
        if self is QualityPreviewRanklabTitlePerTypeQuality.GOOD:
            return good()
        if self is QualityPreviewRanklabTitlePerTypeQuality.NORMAL:
            return normal()
        if self is QualityPreviewRanklabTitlePerTypeQuality.BAD:
            return bad()
