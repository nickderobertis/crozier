

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SourceScoringConfigSourceImportance(enum.StrEnum):
    """
    Importance of the source.
    """

    DEFAULT = "DEFAULT"
    LOW = "LOW"
    HIGH = "HIGH"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SourceScoringConfigSourceImportance.DEFAULT:
            return default()
        if self is SourceScoringConfigSourceImportance.LOW:
            return low()
        if self is SourceScoringConfigSourceImportance.HIGH:
            return high()
