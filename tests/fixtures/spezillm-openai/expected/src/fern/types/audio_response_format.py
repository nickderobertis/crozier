

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AudioResponseFormat(enum.StrEnum):
    """
    The format of the output, in one of these options: `json`, `text`, `srt`, `verbose_json`, or `vtt`.
    """

    JSON = "json"
    TEXT = "text"
    SRT = "srt"
    VERBOSE_JSON = "verbose_json"
    VTT = "vtt"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        srt: typing.Callable[[], T_Result],
        verbose_json: typing.Callable[[], T_Result],
        vtt: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AudioResponseFormat.JSON:
            return json()
        if self is AudioResponseFormat.TEXT:
            return text()
        if self is AudioResponseFormat.SRT:
            return srt()
        if self is AudioResponseFormat.VERBOSE_JSON:
            return verbose_json()
        if self is AudioResponseFormat.VTT:
            return vtt()
