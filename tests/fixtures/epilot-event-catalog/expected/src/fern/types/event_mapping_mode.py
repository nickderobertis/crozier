

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMappingMode(enum.StrEnum):
    GUIDED = "guided"
    JSONATA = "jsonata"

    def visit(self, guided: typing.Callable[[], T_Result], jsonata: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMappingMode.GUIDED:
            return guided()
        if self is EventMappingMode.JSONATA:
            return jsonata()
