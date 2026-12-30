

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeMoonEventInfoPhase(enum.StrEnum):
    UNKNOWN_MOON_PHASE = "UNKNOWN_MOON_PHASE"
    NEW_MOON = "NEW_MOON"
    WAXING_CRESCENT = "WAXING_CRESCENT"
    FIRST_QUARTER_PHASE = "FIRST_QUARTER_PHASE"
    WAXING_GIBBOUS = "WAXING_GIBBOUS"
    FULL_MOON = "FULL_MOON"
    WANING_GIBBOUS = "WANING_GIBBOUS"
    LAST_QUARTER_PHASE = "LAST_QUARTER_PHASE"
    WANING_CRESCENT = "WANING_CRESCENT"

    def visit(
        self,
        unknown_moon_phase: typing.Callable[[], T_Result],
        new_moon: typing.Callable[[], T_Result],
        waxing_crescent: typing.Callable[[], T_Result],
        first_quarter_phase: typing.Callable[[], T_Result],
        waxing_gibbous: typing.Callable[[], T_Result],
        full_moon: typing.Callable[[], T_Result],
        waning_gibbous: typing.Callable[[], T_Result],
        last_quarter_phase: typing.Callable[[], T_Result],
        waning_crescent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.UNKNOWN_MOON_PHASE:
            return unknown_moon_phase()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.NEW_MOON:
            return new_moon()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.WAXING_CRESCENT:
            return waxing_crescent()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.FIRST_QUARTER_PHASE:
            return first_quarter_phase()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.WAXING_GIBBOUS:
            return waxing_gibbous()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.FULL_MOON:
            return full_moon()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.WANING_GIBBOUS:
            return waning_gibbous()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.LAST_QUARTER_PHASE:
            return last_quarter_phase()
        if self is NlpSemanticParsingDatetimeMoonEventInfoPhase.WANING_CRESCENT:
            return waning_crescent()
