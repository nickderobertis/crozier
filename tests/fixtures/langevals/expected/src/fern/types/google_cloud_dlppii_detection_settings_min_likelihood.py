

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudDlppiiDetectionSettingsMinLikelihood(enum.StrEnum):
    """
    The minimum confidence required for failing the evaluation on a PII match.
    """

    VERY_UNLIKELY = "VERY_UNLIKELY"
    UNLIKELY = "UNLIKELY"
    POSSIBLE = "POSSIBLE"
    LIKELY = "LIKELY"
    VERY_LIKELY = "VERY_LIKELY"

    def visit(
        self,
        very_unlikely: typing.Callable[[], T_Result],
        unlikely: typing.Callable[[], T_Result],
        possible: typing.Callable[[], T_Result],
        likely: typing.Callable[[], T_Result],
        very_likely: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudDlppiiDetectionSettingsMinLikelihood.VERY_UNLIKELY:
            return very_unlikely()
        if self is GoogleCloudDlppiiDetectionSettingsMinLikelihood.UNLIKELY:
            return unlikely()
        if self is GoogleCloudDlppiiDetectionSettingsMinLikelihood.POSSIBLE:
            return possible()
        if self is GoogleCloudDlppiiDetectionSettingsMinLikelihood.LIKELY:
            return likely()
        if self is GoogleCloudDlppiiDetectionSettingsMinLikelihood.VERY_LIKELY:
            return very_likely()
