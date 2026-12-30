

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeMoonEventInfoType(enum.StrEnum):
    INVALID_MOON_EVENT = "INVALID_MOON_EVENT"
    MOONRISE = "MOONRISE"
    MOONSET = "MOONSET"

    def visit(
        self,
        invalid_moon_event: typing.Callable[[], T_Result],
        moonrise: typing.Callable[[], T_Result],
        moonset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeMoonEventInfoType.INVALID_MOON_EVENT:
            return invalid_moon_event()
        if self is NlpSemanticParsingDatetimeMoonEventInfoType.MOONRISE:
            return moonrise()
        if self is NlpSemanticParsingDatetimeMoonEventInfoType.MOONSET:
            return moonset()
