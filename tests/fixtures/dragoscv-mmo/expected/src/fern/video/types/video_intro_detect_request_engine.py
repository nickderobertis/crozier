

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VideoIntroDetectRequestEngine(enum.StrEnum):
    SILENCE = "silence"
    CHROMAPRINT = "chromaprint"

    def visit(self, silence: typing.Callable[[], T_Result], chromaprint: typing.Callable[[], T_Result]) -> T_Result:
        if self is VideoIntroDetectRequestEngine.SILENCE:
            return silence()
        if self is VideoIntroDetectRequestEngine.CHROMAPRINT:
            return chromaprint()
