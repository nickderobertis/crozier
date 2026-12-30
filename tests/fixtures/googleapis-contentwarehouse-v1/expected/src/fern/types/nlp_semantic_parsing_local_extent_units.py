

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalExtentUnits(enum.StrEnum):
    METER = "METER"
    KILOMETER = "KILOMETER"
    FOOT = "FOOT"
    YARD = "YARD"
    MILE = "MILE"
    BLOCK = "BLOCK"
    MINUTE = "MINUTE"
    HOUR = "HOUR"
    OTHER_UNITS = "OTHER_UNITS"

    def visit(
        self,
        meter: typing.Callable[[], T_Result],
        kilometer: typing.Callable[[], T_Result],
        foot: typing.Callable[[], T_Result],
        yard: typing.Callable[[], T_Result],
        mile: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
        minute: typing.Callable[[], T_Result],
        hour: typing.Callable[[], T_Result],
        other_units: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalExtentUnits.METER:
            return meter()
        if self is NlpSemanticParsingLocalExtentUnits.KILOMETER:
            return kilometer()
        if self is NlpSemanticParsingLocalExtentUnits.FOOT:
            return foot()
        if self is NlpSemanticParsingLocalExtentUnits.YARD:
            return yard()
        if self is NlpSemanticParsingLocalExtentUnits.MILE:
            return mile()
        if self is NlpSemanticParsingLocalExtentUnits.BLOCK:
            return block()
        if self is NlpSemanticParsingLocalExtentUnits.MINUTE:
            return minute()
        if self is NlpSemanticParsingLocalExtentUnits.HOUR:
            return hour()
        if self is NlpSemanticParsingLocalExtentUnits.OTHER_UNITS:
            return other_units()
