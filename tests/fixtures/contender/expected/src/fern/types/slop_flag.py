

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SlopFlag(enum.StrEnum):
    GENERIC_PHRASING = "generic-phrasing"
    LLM_TELL = "llm-tell"
    CLICHE = "cliche"
    TONAL_BLANDNESS = "tonal-blandness"
    OFF_VOICE = "off-voice"

    def visit(
        self,
        generic_phrasing: typing.Callable[[], T_Result],
        llm_tell: typing.Callable[[], T_Result],
        cliche: typing.Callable[[], T_Result],
        tonal_blandness: typing.Callable[[], T_Result],
        off_voice: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SlopFlag.GENERIC_PHRASING:
            return generic_phrasing()
        if self is SlopFlag.LLM_TELL:
            return llm_tell()
        if self is SlopFlag.CLICHE:
            return cliche()
        if self is SlopFlag.TONAL_BLANDNESS:
            return tonal_blandness()
        if self is SlopFlag.OFF_VOICE:
            return off_voice()
