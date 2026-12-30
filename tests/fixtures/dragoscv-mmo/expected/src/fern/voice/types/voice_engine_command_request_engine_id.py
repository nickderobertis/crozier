

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VoiceEngineCommandRequestEngineId(enum.StrEnum):
    DEMUCS = "demucs"
    RVC = "rvc"
    ACE_STEP = "ace-step"
    FISH_SPEECH = "fish-speech"

    def visit(
        self,
        demucs: typing.Callable[[], T_Result],
        rvc: typing.Callable[[], T_Result],
        ace_step: typing.Callable[[], T_Result],
        fish_speech: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VoiceEngineCommandRequestEngineId.DEMUCS:
            return demucs()
        if self is VoiceEngineCommandRequestEngineId.RVC:
            return rvc()
        if self is VoiceEngineCommandRequestEngineId.ACE_STEP:
            return ace_step()
        if self is VoiceEngineCommandRequestEngineId.FISH_SPEECH:
            return fish_speech()
