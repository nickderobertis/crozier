

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchFieldOfStudyInfoIsAboveThreshold(enum.StrEnum):
    """
    If set to true, it means that the probability is at least the threshold value specified from the corresponding saved model config. Thresholds for different fields may be different.
    """

    BOOLEAN_WITH_UNDEFINED_UNDEFINED = "BOOLEAN_WITH_UNDEFINED_UNDEFINED"
    BOOLEAN_WITH_UNDEFINED_TRUE = "BOOLEAN_WITH_UNDEFINED_TRUE"
    BOOLEAN_WITH_UNDEFINED_FALSE = "BOOLEAN_WITH_UNDEFINED_FALSE"

    def visit(
        self,
        boolean_with_undefined_undefined: typing.Callable[[], T_Result],
        boolean_with_undefined_true: typing.Callable[[], T_Result],
        boolean_with_undefined_false: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchFieldOfStudyInfoIsAboveThreshold.BOOLEAN_WITH_UNDEFINED_UNDEFINED:
            return boolean_with_undefined_undefined()
        if self is ResearchScienceSearchFieldOfStudyInfoIsAboveThreshold.BOOLEAN_WITH_UNDEFINED_TRUE:
            return boolean_with_undefined_true()
        if self is ResearchScienceSearchFieldOfStudyInfoIsAboveThreshold.BOOLEAN_WITH_UNDEFINED_FALSE:
            return boolean_with_undefined_false()
