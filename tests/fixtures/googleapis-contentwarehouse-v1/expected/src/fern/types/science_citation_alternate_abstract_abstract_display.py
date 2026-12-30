

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationAlternateAbstractAbstractDisplay(enum.StrEnum):
    UNKNOWN_ABSTRACT_DISPLAY = "UNKNOWN_ABSTRACT_DISPLAY"
    MAIN_ABSTRACT_DISPLAY = "MAIN_ABSTRACT_DISPLAY"
    GRAPHICAL_ABSTRACT_DISPLAY = "GRAPHICAL_ABSTRACT_DISPLAY"
    SUMMARY_ABSTRACT_DISPLAY = "SUMMARY_ABSTRACT_DISPLAY"
    HIGHLIGHTS_ABSTRACT_DISPLAY = "HIGHLIGHTS_ABSTRACT_DISPLAY"

    def visit(
        self,
        unknown_abstract_display: typing.Callable[[], T_Result],
        main_abstract_display: typing.Callable[[], T_Result],
        graphical_abstract_display: typing.Callable[[], T_Result],
        summary_abstract_display: typing.Callable[[], T_Result],
        highlights_abstract_display: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScienceCitationAlternateAbstractAbstractDisplay.UNKNOWN_ABSTRACT_DISPLAY:
            return unknown_abstract_display()
        if self is ScienceCitationAlternateAbstractAbstractDisplay.MAIN_ABSTRACT_DISPLAY:
            return main_abstract_display()
        if self is ScienceCitationAlternateAbstractAbstractDisplay.GRAPHICAL_ABSTRACT_DISPLAY:
            return graphical_abstract_display()
        if self is ScienceCitationAlternateAbstractAbstractDisplay.SUMMARY_ABSTRACT_DISPLAY:
            return summary_abstract_display()
        if self is ScienceCitationAlternateAbstractAbstractDisplay.HIGHLIGHTS_ABSTRACT_DISPLAY:
            return highlights_abstract_display()
