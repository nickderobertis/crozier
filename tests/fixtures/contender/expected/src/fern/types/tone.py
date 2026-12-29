

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Tone(enum.StrEnum):
    CORPORATE = "corporate"
    STARTUP = "startup"
    TECHNICAL = "technical"
    FORMAL = "formal"

    def visit(
        self,
        corporate: typing.Callable[[], T_Result],
        startup: typing.Callable[[], T_Result],
        technical: typing.Callable[[], T_Result],
        formal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Tone.CORPORATE:
            return corporate()
        if self is Tone.STARTUP:
            return startup()
        if self is Tone.TECHNICAL:
            return technical()
        if self is Tone.FORMAL:
            return formal()
