

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VoiceEngine(enum.StrEnum):
    XTTS = "xtts"
    F5 = "f5"

    def visit(self, xtts: typing.Callable[[], T_Result], f5: typing.Callable[[], T_Result]) -> T_Result:
        if self is VoiceEngine.XTTS:
            return xtts()
        if self is VoiceEngine.F5:
            return f5()
