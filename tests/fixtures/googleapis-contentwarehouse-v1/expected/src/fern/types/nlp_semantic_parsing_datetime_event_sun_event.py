

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeEventSunEvent(enum.StrEnum):
    INVALID_SUN_EVENT = "INVALID_SUN_EVENT"
    SUNRISE = "SUNRISE"
    SUNSET = "SUNSET"
    DAWN = "DAWN"
    DUSK = "DUSK"

    def visit(
        self,
        invalid_sun_event: typing.Callable[[], T_Result],
        sunrise: typing.Callable[[], T_Result],
        sunset: typing.Callable[[], T_Result],
        dawn: typing.Callable[[], T_Result],
        dusk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeEventSunEvent.INVALID_SUN_EVENT:
            return invalid_sun_event()
        if self is NlpSemanticParsingDatetimeEventSunEvent.SUNRISE:
            return sunrise()
        if self is NlpSemanticParsingDatetimeEventSunEvent.SUNSET:
            return sunset()
        if self is NlpSemanticParsingDatetimeEventSunEvent.DAWN:
            return dawn()
        if self is NlpSemanticParsingDatetimeEventSunEvent.DUSK:
            return dusk()
